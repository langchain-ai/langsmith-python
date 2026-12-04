"""Client instrumentation for Google ADK using wrapt."""

from __future__ import annotations

import asyncio
import contextlib
import contextvars
import json
import logging
import time
from collections.abc import Callable, Iterator
from contextlib import aclosing
from dataclasses import dataclass
from datetime import datetime, timezone
from functools import partial
from typing import Any, Optional
from urllib.parse import quote

from langsmith import utils as ls_utils
from langsmith._internal import _context
from langsmith.address import AgentAddress
from langsmith._internal._package_version import get_package_version
from langsmith.run_helpers import _CONTEXT_KEYS, get_current_run_tree, set_tracing_parent, trace

from ._config import get_tracing_config
from ._messages import (
    ToolIdState,
    _assistant_content,
    convert_llm_request_to_messages,
    has_function_calls,
)
from ._usage import extract_model_name, extract_usage_from_response

_LS_PROVIDER_VERTEXAI = "google_vertexai"
_LS_PROVIDER_GOOGLE_AI = "google_ai"


def extract_tools_from_llm_request(llm_request: Any) -> list[dict[str, Any]]:
    """Extract tool definitions from LlmRequest and convert to OpenAI format."""
    config = getattr(llm_request, "config", None)
    if not config:
        return []

    tools_list = getattr(config, "tools", None)
    if not tools_list:
        return []

    result = []
    for tool in tools_list:
        for func_decl in getattr(tool, "function_declarations", None) or []:
            try:
                dumped = func_decl.model_dump(exclude_none=True)
                result.append(
                    {
                        "type": "function",
                        "function": dumped,
                    }
                )
            except Exception:
                pass

    return result


def _get_ls_provider() -> str:
    """Detect provider based on GOOGLE_GENAI_USE_VERTEXAI env var."""
    import os

    use_vertexai = os.environ.get("GOOGLE_GENAI_USE_VERTEXAI", "0").lower() in (
        "1",
        "true",
        "yes",
    )
    return _LS_PROVIDER_VERTEXAI if use_vertexai else _LS_PROVIDER_GOOGLE_AI


logger = logging.getLogger(__name__)

TRACE_CHAIN_NAME = "google_adk.session"


# Attribute name used to bridge the root run from Runner.run (sync) into the
# background thread where Runner.run_async executes. Runner.run spins up a
# new thread for its internal asyncio event loop, so context vars don't
# propagate automatically. Storing the run on the instance (a plain object
# attribute) crosses the thread boundary, and wrap_runner_run_async picks it
# up and re-establishes it as a context var.
_SYNC_ROOT_RUN_ATTR = "_langsmith_root_runs"
_CLOSED_EARLY = "Closed before the run finished"


@dataclass
class _ToolFrame:
    """The ADK tool call currently executing, for runners the tool starts."""

    tool: Any
    run_id: Any
    call_id: Optional[str]
    parent_conversation: Optional[str]
    handed_off: bool = False


_TOOL_FRAME: contextvars.ContextVar[Optional[_ToolFrame]] = contextvars.ContextVar(
    "langsmith_google_adk_tool_frame", default=None
)


def _conversation_key(metadata: dict[str, Any]) -> Optional[str]:
    """Return Trajectory's key for the conversation that metadata places a run in."""
    conversation = metadata.get("conversation")
    if isinstance(conversation, dict):
        conversation = conversation.get("id")
    if not (isinstance(conversation, str) and conversation):
        conversation = metadata.get("conversation_id")
    if isinstance(conversation, str) and conversation:
        return f"conversation:{conversation}"
    if metadata.get("ls_agent_type") == "root":
        return "root"
    return None


def _effective_metadata(parent: Any, configured: Optional[dict[str, Any]] = None) -> dict[str, Any]:
    """Metadata a new run under ``parent`` would carry from its parent, context, and configuration."""
    return {
        **((parent.metadata if parent is not None else None) or {}),
        **(configured or {}),
        **(_context._METADATA.get() or _context._GLOBAL_METADATA or {}),
    }


def _agent_scope(runner: Any, parent: Any, configured: Optional[dict[str, Any]]) -> tuple[dict[str, Any], bool]:
    """Return the metadata classifying a runner's agent, and whether it must override context.

    A runner started inside an ADK tool call (for example by ``AgentTool``)
    is a subagent with its own conversation, spawned by that call. Any other
    runner is the root agent, unless a caller already classified it.
    """
    frame = _TOOL_FRAME.get()
    if frame is not None and parent is not None and str(frame.run_id) in (parent.dotted_order or ""):
        agent = getattr(runner, "agent", None)
        scope: dict[str, Any] = {
            "ls_agent_type": "subagent",
            "conversation": f"adk:{frame.run_id}",
            "ls_subagent_type": getattr(agent, "name", None) or type(agent).__name__,
        }
        if frame.parent_conversation:
            parent_key = frame.parent_conversation
            reference = "c:" + (parent_key if parent_key == "root" else quote(parent_key, safe=""))
            if frame.call_id:
                reference += f":t:{quote(frame.call_id, safe='')}"
            scope["ls_spawned_by"] = reference
        return scope, True
    if _effective_metadata(parent, configured).get("ls_agent_type"):
        return {}, False
    return {"ls_agent_type": "root"}, False


@contextlib.contextmanager
def _runner_scope(overrides: dict[str, Any]) -> Iterator[None]:
    """Run a runner with its classification in context and no enclosing tool call."""
    previous_metadata = _context._METADATA.get()
    previous_frame = _TOOL_FRAME.get()
    if overrides:
        _context._METADATA.set({**(previous_metadata or _context._GLOBAL_METADATA or {}), **overrides})
    _TOOL_FRAME.set(None)
    try:
        yield
    finally:
        _TOOL_FRAME.set(previous_frame)
        _context._METADATA.set(previous_metadata)


class _OpenRuns:
    """Runs a runner stream opened that are still open, and the task advancing it now."""

    def __init__(self) -> None:
        self.closers: dict[int, Callable[[], None]] = {}
        self.settlers: dict[int, Callable[[], None]] = {}
        self.driver: Optional[asyncio.Task[Any]] = None


_OPEN_RUNS: contextvars.ContextVar[Optional[_OpenRuns]] = contextvars.ContextVar(
    "_langsmith_adk_open_runs", default=None
)


def _tracing_vars() -> tuple[contextvars.ContextVar[Any], ...]:
    return (*_CONTEXT_KEYS.values(), _TOOL_FRAME, _OPEN_RUNS)


@contextlib.contextmanager
def _with_stream(registry: str, callback: Callable[[], None]) -> Iterator[None]:
    """Have the enclosing runner stream call ``callback`` if it is closed early (``closers``) or finishes (``settlers``).

    Older ADK releases, and agents that forward another runner's events
    without closing it, leave inner generators for the event loop to
    finalize, so their runs would otherwise stay open after the runner
    stream closes. ADK 1.x agents such as ``LoopAgent`` can also return
    without closing an inner generator that already yielded its last event.
    """
    callbacks = getattr(_OPEN_RUNS.get(), registry, None)
    key = id(callback)
    if callbacks is not None:
        callbacks[key] = callback
    try:
        yield
    finally:
        if callbacks is not None:
            callbacks.pop(key, None)


def _run_all(callbacks: dict[int, Callable[[], None]]) -> None:
    for callback in reversed(list(callbacks.values())):
        try:
            callback()
        except Exception as e:
            logger.debug(f"Failed to end run with its stream: {e}")
    callbacks.clear()


def _end_trace(tracer: trace) -> None:
    """End a ``trace`` block's run now, instead of when the block exits."""
    run = tracer.new_run
    if run is None or not tracer._end_on_exit:
        return
    tracer._end_on_exit = False
    run.end(error=_CLOSED_EARLY)
    if tracer.old_ctx is not None and ls_utils.tracing_is_enabled(tracer.old_ctx) is True and not tracer._untraced:
        run.patch()


def _traced_parent() -> Any:
    """The run to nest a span under, unless tracing is turned off here."""
    if not ls_utils.tracing_is_enabled():
        return None
    return get_current_run_tree()


def _noop() -> None:
    pass


def _reports() -> bool:
    """Whether spans started here are sent, not only kept locally."""
    return ls_utils.tracing_is_enabled() is True


class _StreamContext:
    """Tracing context owned by one event stream.

    A wrapped stream holds open trace scopes across its yields. Its consumer
    may advance or close it from any task or context, so each step swaps the
    stream's own tracing state in and the consumer's back out.
    """

    def __init__(self) -> None:
        self._vars = _tracing_vars()
        self._own: Optional[list[Any]] = None

    @contextlib.contextmanager
    def step(self) -> Iterator[None]:
        consumer = [v.get() for v in self._vars]
        if self._own is not None:
            for var, value in zip(self._vars, self._own):
                var.set(value)
        try:
            yield
        finally:
            self._own = [v.get() for v in self._vars]
            for var, value in zip(self._vars, consumer):
                var.set(value)


def _isolated(stream: Iterator[Any]) -> Iterator[Any]:
    """Drive a traced sync stream in its own tracing context."""
    ctx = _StreamContext()
    try:
        while True:
            with ctx.step():
                try:
                    event = next(stream)
                except StopIteration:
                    return
            yield event
    finally:
        with ctx.step():
            close = getattr(stream, "close", None)
            if close is not None:
                close()


async def _isolated_async(stream: Any) -> Any:
    """Drive a traced async stream in its own tracing context.

    If it is closed before it finishes, runs opened inside it that are still
    open are ended then. An enclosing stream closed early ends this one's the
    same way if it was advancing this one, but not if this one runs in a task
    of its own, such as a runner started in the background.
    """
    ctx = _StreamContext()
    runs = _OpenRuns()
    enclosing = _OPEN_RUNS.get()
    attached = False
    finished = False

    def close() -> None:
        if attached:
            _run_all(runs.closers)

    with _with_stream("closers", close):
        try:
            while True:
                task = asyncio.current_task()
                attached = enclosing is not None and task is not None and enclosing.driver is task
                with ctx.step():
                    _OPEN_RUNS.set(runs)
                    runs.driver = task
                    try:
                        event = await stream.__anext__()
                    except StopAsyncIteration:
                        finished = True
                        _run_all(runs.settlers)
                        return
                    finally:
                        runs.driver = None
                yield event
        finally:
            with ctx.step():
                try:
                    await stream.aclose()
                finally:
                    if not finished:
                        _run_all(runs.closers)


def _extract_text_from_content(content: Any) -> Optional[str]:
    if content is None:
        return None
    parts = getattr(content, "parts", None)
    if not parts:
        return None
    text_parts = [str(p.text) for p in parts if getattr(p, "text", None)]
    return " ".join(text_parts) if text_parts else None


def _iter_invocation_events(ctx: Any) -> list[Any]:
    """Get session events for the current invocation."""
    session = getattr(ctx, "session", None)
    if session is None:
        return []
    invocation_id = getattr(ctx, "invocation_id", None)
    events = getattr(session, "events", None) or []
    if invocation_id is None:
        return list(events)
    return [e for e in events if getattr(e, "invocation_id", None) == invocation_id]


def _extract_latest_invocation_text(ctx: Any) -> Optional[str]:
    """Get the latest text from session events for the current invocation."""
    for event in reversed(_iter_invocation_events(ctx)):
        text = _extract_text_from_content(getattr(event, "content", None))
        if text:
            return text
    return None


def _bridge_key(kwargs: Any) -> tuple[Any, Any]:
    return kwargs.get("user_id"), kwargs.get("session_id")


def _sync_bridge(instance: Any) -> dict[tuple[Any, Any], list[Any]]:
    bridge = getattr(instance, _SYNC_ROOT_RUN_ATTR, None)
    if bridge is None:
        bridge = {}
        setattr(instance, _SYNC_ROOT_RUN_ATTR, bridge)
    return bridge


def wrap_runner_run(wrapped: Any, instance: Any, args: Any, kwargs: Any) -> Any:
    """Wrap Runner.run to create a root trace for synchronous execution.

    Runner.run internally starts a new thread to run its async event loop, so
    context vars set here would not be visible to code running in that thread.
    We bridge the gap by storing the root run on the instance (a plain object
    attribute that IS visible across threads), keyed by this call's user and
    session, so that the one wrap_runner_run_async call this run makes can
    re-establish it as a context var inside the async event loop.
    """
    config = get_tracing_config()
    trace_name = config.get("name") or TRACE_CHAIN_NAME

    trace_inputs: dict[str, Any] = {}
    if new_message := kwargs.get("new_message"):
        if text := _extract_text_from_content(new_message):
            trace_inputs["input"] = text

    trace_metadata: dict[str, Any] = {
        "ls_provider": _get_ls_provider(),
        "ls_integration": "google-adk",
        "ls_integration_version": get_package_version("google-adk"),
        **(config.get("metadata") or {}),
    }
    if app_name := getattr(instance, "app_name", None):
        trace_metadata["app_name"] = app_name
    if user_id := kwargs.get("user_id"):
        trace_metadata["user_id"] = user_id
    if session_id := kwargs.get("session_id"):
        trace_metadata["session_id"] = session_id

    def _trace_run():
        scope, override_context = _agent_scope(instance, get_current_run_tree(), config.get("metadata"))
        trace_metadata.update(scope)
        with (
            _runner_scope(scope if override_context else {}),
            trace(
                name=trace_name,
                run_type="chain",
                inputs=trace_inputs,
                project_name=config.get("project_name"),
                address=config.get("address"),
                tags=config.get("tags"),
                metadata=trace_metadata,
            ) as root_run,
        ):
            bridge = _sync_bridge(instance)
            key = _bridge_key(kwargs)
            bridge.setdefault(key, []).append(root_run)
            try:
                try:
                    events = list(wrapped(*args, **kwargs))
                finally:
                    pending = bridge.get(key)
                    if pending and root_run in pending:
                        pending.remove(root_run)
                    if not pending:
                        bridge.pop(key, None)
                final_output = None
                for event in reversed(events):
                    if content := getattr(event, "content", None):
                        if text := _extract_text_from_content(content):
                            final_output = text
                            break
                root_run.end(outputs={"output": final_output} if final_output else None)
                yield from events
            except Exception as e:
                root_run.end(error=str(e))
                raise

    return _isolated(_trace_run())


async def wrap_runner_run_async(wrapped: Any, instance: Any, args: Any, kwargs: Any) -> Any:
    """Wrap Runner.run_async to create a root trace for asynchronous execution.

    When called from the background thread spawned by Runner.run, the root run
    stored on the instance is re-established as a context var so that
    wrap_agent_run_async and wrap_flow_call_llm_async can find the parent via
    get_current_run_tree().
    """
    pending = getattr(instance, _SYNC_ROOT_RUN_ATTR, {}).get(_bridge_key(kwargs))
    root_run = pending.pop(0) if pending else None
    if root_run is not None:
        # sync bridge: re-establish root run as context var in this thread
        with set_tracing_parent(root_run):
            async with aclosing(wrapped(*args, **kwargs)) as agen:
                async for event in agen:
                    yield event
        return

    config = get_tracing_config()
    trace_name = config.get("name") or TRACE_CHAIN_NAME

    trace_inputs: dict[str, Any] = {}
    if new_message := kwargs.get("new_message"):
        if text := _extract_text_from_content(new_message):
            trace_inputs["input"] = text

    trace_metadata: dict[str, Any] = {
        "ls_provider": _get_ls_provider(),
        "ls_integration": "google-adk",
        "ls_integration_version": get_package_version("google-adk"),
        **(config.get("metadata") or {}),
    }
    if app_name := getattr(instance, "app_name", None):
        trace_metadata["app_name"] = app_name
    if user_id := kwargs.get("user_id"):
        trace_metadata["user_id"] = user_id
    if session_id := kwargs.get("session_id"):
        trace_metadata["session_id"] = session_id
    scope, override_context = _agent_scope(instance, get_current_run_tree(), config.get("metadata"))
    trace_metadata.update(scope)

    async def _trace_run_async() -> Any:
        tracer = trace(
            name=trace_name,
            run_type="chain",
            inputs=trace_inputs,
            project_name=config.get("project_name"),
            address=config.get("address"),
            tags=config.get("tags"),
            metadata=trace_metadata,
        )
        with _runner_scope(scope if override_context else {}), _with_stream("closers", partial(_end_trace, tracer)):
            async with tracer as run:
                try:
                    final_output: Optional[str] = None
                    async with aclosing(wrapped(*args, **kwargs)) as agen:
                        async for event in agen:
                            if content := getattr(event, "content", None):
                                if text := _extract_text_from_content(content):
                                    final_output = text
                            yield event
                    run.end(outputs={"output": final_output} if final_output else None)
                except Exception as e:
                    run.end(error=str(e))
                    raise

    async with aclosing(_isolated_async(_trace_run_async())) as events:
        async for event in events:
            yield event


async def wrap_agent_run_async(wrapped: Any, instance: Any, args: Any, kwargs: Any) -> Any:
    """Wrap BaseAgent.run_async to create a chain span for each agent invocation."""
    parent = get_current_run_tree()
    if not parent:
        async with aclosing(wrapped(*args, **kwargs)) as agen:
            async for event in agen:
                yield event
        return

    ctx = args[0] if args else kwargs.get("parent_context")
    agent_name = getattr(instance, "name", None) or type(instance).__name__

    inputs: dict[str, Any] = {}
    if ctx is not None:
        if latest := _extract_latest_invocation_text(ctx):
            inputs["input"] = latest

    tracer = trace(name=agent_name, run_type="chain", inputs=inputs)

    # Registered outside the trace so a stream close that races its teardown,
    # which runs in a worker thread, still ends the run.
    with _with_stream("closers", partial(_end_trace, tracer)):
        async with tracer as agent_run:
            try:
                final_output: Optional[str] = None
                async with aclosing(wrapped(*args, **kwargs)) as agen:
                    async for event in agen:
                        if content := getattr(event, "content", None):
                            if text := _extract_text_from_content(content):
                                final_output = text
                        yield event
                agent_run.end(outputs={"output": final_output} if final_output else None)
            except Exception as e:
                agent_run.end(error=str(e))
                raise


async def _trace_tool_call(tool: Any, tool_args: Any, tool_context: Any, call: Any, *, dispatched: bool = False) -> Any:
    """Run one ADK tool call inside a tool span.

    Only a call ADK's own dispatch makes is ended with an enclosing runner
    stream closed early; a tool someone runs directly, perhaps in a task of
    its own, finishes on its own.
    """
    parent = _traced_parent()
    if not parent:
        return await call()

    tool_name = getattr(tool, "name", None) or type(tool).__name__
    inputs = tool_args if isinstance(tool_args, dict) else {"args": tool_args}

    start_time = time.time()
    tool_run = parent.create_child(
        name=tool_name,
        run_type="tool",
        inputs=inputs,
        extra={"metadata": {"ls_provider": _get_ls_provider()}},
        start_time=datetime.fromtimestamp(start_time, tz=timezone.utc),
    )
    post, patch = (tool_run.post, tool_run.patch) if _reports() else (_noop, _noop)

    try:
        post()
    except Exception as e:
        logger.debug(f"Failed to post tool run: {e}")

    call_id = getattr(tool_context, "function_call_id", None)
    frame = _ToolFrame(
        tool=tool,
        run_id=tool_run.id,
        call_id=str(call_id) if call_id else None,
        parent_conversation=_conversation_key(_effective_metadata(parent)),
        handed_off=not dispatched,
    )

    def _close() -> None:
        if tool_run.end_time is None:
            tool_run.end(error=_CLOSED_EARLY)
            patch()

    token = _TOOL_FRAME.set(frame)
    try:
        closing = _with_stream("closers", _close) if dispatched else contextlib.nullcontext()
        with closing, set_tracing_parent(tool_run):
            result = await call()
        if tool_run.end_time is not None:
            return result
        if isinstance(result, dict):
            outputs = result
        elif isinstance(result, list):
            outputs = {"content": result}
        elif result is not None:
            outputs = {"output": str(result)}
        else:
            outputs = {}
        tool_run.end(outputs=outputs)
        try:
            patch()
        except Exception as e:
            logger.debug(f"Failed to patch tool run: {e}")
        return result
    except BaseException as e:
        if tool_run.end_time is None:
            tool_run.end(error=str(e) or type(e).__name__)
            try:
                patch()
            except Exception as patch_e:
                logger.debug(f"Failed to patch tool run on error: {patch_e}")
        raise
    finally:
        _TOOL_FRAME.reset(token)


def _is_traced_dispatch(tool: Any, *, hand_off: bool = False) -> bool:
    """Whether the active run is the span ADK's dispatch opened for this tool.

    With ``hand_off``, only the tool's first run under that dispatch counts;
    another run of the same tool, say one it starts in the background, gets
    its own span.
    """
    frame = _TOOL_FRAME.get()
    current = get_current_run_tree()
    if frame is None or frame.tool is not tool or current is None or current.id != frame.run_id:
        return False
    if hand_off:
        if frame.handed_off:
            return False
        frame.handed_off = True
    return True


async def wrap_call_tool_async(wrapped: Any, instance: Any, args: Any, kwargs: Any) -> Any:
    """Wrap ADK's tool dispatch, which every tool type passes through."""
    tool = args[0] if args else kwargs.get("tool")
    tool_args = args[1] if len(args) > 1 else kwargs.get("args", {})
    tool_context = args[2] if len(args) > 2 else kwargs.get("tool_context")
    if _is_traced_dispatch(tool):
        return await wrapped(*args, **kwargs)
    return await _trace_tool_call(tool, tool_args, tool_context, lambda: wrapped(*args, **kwargs), dispatched=True)


async def wrap_tool_run_async(wrapped: Any, instance: Any, args: Any, kwargs: Any) -> Any:
    """Wrap BaseTool.run_async (all tool subclasses) to trace tool invocations.

    Calls ADK's dispatch already traced pass straight through.
    """
    if _is_traced_dispatch(instance, hand_off=True):
        return await wrapped(*args, **kwargs)
    tool_args = kwargs.get("args") or (args[0] if args else {})
    return await _trace_tool_call(instance, tool_args, kwargs.get("tool_context"), lambda: wrapped(*args, **kwargs))


def _session_call_ids(session_events: Any, events_before: Optional[int], agent_name: Optional[str]) -> list[Any]:
    """Return the function calls this agent's events added to the session during an LLM call.

    Older ADK releases assign ``adk-`` ids to a copy of the model response, so the
    response the LLM run saw has none.
    """
    if events_before is None or not isinstance(session_events, list):
        return []
    calls = []
    for event in session_events[events_before:]:
        if getattr(event, "author", None) != agent_name:
            continue
        for part in getattr(getattr(event, "content", None), "parts", None) or []:
            fc = getattr(part, "function_call", None)
            if fc is not None and getattr(fc, "id", None):
                calls.append(fc)
    return calls


def _take_session_call_id(session_calls: list[Any], fc: Any) -> Optional[str]:
    """Pop the first session call made with the same name and arguments as ``fc``."""
    for i, candidate in enumerate(session_calls):
        if candidate.name == getattr(fc, "name", None) and (candidate.args or {}) == (getattr(fc, "args", None) or {}):
            return str(session_calls.pop(i).id)
    return None


def _determine_llm_call_type(llm_request: Any, llm_response: Any) -> str:
    try:
        for content in getattr(llm_request, "contents", None) or []:
            for part in getattr(content, "parts", None) or []:
                if hasattr(part, "function_response") and part.function_response:
                    return "response_generation"
        if has_function_calls(llm_response):
            return "tool_selection"
        return "direct_response"
    except Exception:
        return "unknown"


async def wrap_flow_call_llm_async(wrapped: Any, instance: Any, args: Any, kwargs: Any) -> Any:
    """Wrap BaseLlmFlow._call_llm_async to capture LLM calls with TTFT tracking."""
    parent = _traced_parent()
    if not parent:
        async with aclosing(wrapped(*args, **kwargs)) as agen:
            async for event in agen:
                yield event
        return

    llm_request = args[1] if len(args) > 1 else kwargs.get("llm_request")

    start_time = time.time()
    # Anchor start time now, but capture inputs later:
    # ADK's before_model_callback mutates llm_request in-place in wrapped().
    llm_run = parent.create_child(
        name="google_adk_llm",
        run_type="llm",
        inputs={},
        extra={"metadata": {"ls_provider": _get_ls_provider()}},
        start_time=datetime.fromtimestamp(start_time, tz=timezone.utc),
    )
    post, patch = (llm_run.post, llm_run.patch) if _reports() else (_noop, _noop)

    posted = False
    invocation_context = args[0] if args else kwargs.get("invocation_context")
    session_events = getattr(getattr(invocation_context, "session", None), "events", None)
    agent_name = getattr(getattr(invocation_context, "agent", None), "name", None)
    id_state = ToolIdState(session_events)
    events_before = len(session_events) if isinstance(session_events, list) else None

    def _capture_inputs_and_post() -> None:
        """Capture the final llm_request state and post the run (idempotent)."""
        nonlocal posted
        if posted:
            return

        model_name = extract_model_name(llm_request) if llm_request else None
        messages = (
            convert_llm_request_to_messages(
                llm_request,
                id_state,
                session_events,
                agent_name,
                getattr(getattr(invocation_context, "run_config", None), "model_input_context", None),
                getattr(invocation_context, "user_content", None),
            )
            if llm_request
            else None
        )
        tools = extract_tools_from_llm_request(llm_request) if llm_request else []

        if messages:
            llm_run.inputs = {"messages": messages}
        if model_name:
            llm_run.name = model_name
            llm_run.extra.setdefault("metadata", {})["ls_model_name"] = model_name
        if tools:
            llm_run.extra.setdefault("invocation_params", {})["tools"] = tools

        posted = True
        try:
            post()
        except Exception as e:
            logger.debug(f"Failed to post LLM run: {e}")

    first_token_time: Optional[float] = None
    last_event = None
    event_with_content = None

    def _finish() -> None:
        """Record the response and end the run, unless its stream already ended it."""
        if llm_run.end_time is not None:
            return
        # Record the run even if no event was yielded.
        _capture_inputs_and_post()

        outputs: dict[str, Any] = {"role": "assistant"}
        content_source = event_with_content or last_event

        if content_source and hasattr(content_source, "content") and content_source.content:
            parts = getattr(content_source.content, "parts", None) or []
            text_parts: list[str] = []
            reasoning: list[str] = []
            tool_calls: list[dict[str, Any]] = []

            explicit = {
                str(p.function_call.id) for p in parts if getattr(getattr(p, "function_call", None), "id", None)
            }
            session_ids = [
                c for c in _session_call_ids(session_events, events_before, agent_name) if str(c.id) not in explicit
            ]
            for part in parts:
                if getattr(part, "thought", None) and getattr(part, "text", None):
                    reasoning.append(str(part.text))
                elif hasattr(part, "text") and part.text:
                    text_parts.append(str(part.text))
                elif hasattr(part, "function_call") and part.function_call:
                    fc = part.function_call
                    tool_calls.append(
                        {
                            "id": id_state.call_id(
                                {
                                    "id": getattr(fc, "id", None) or _take_session_call_id(session_ids, fc),
                                    "name": getattr(fc, "name", ""),
                                }
                            ),
                            "type": "function",
                            "function": {
                                "name": getattr(fc, "name", ""),
                                "arguments": json.dumps(
                                    dict(fc.args) if getattr(fc, "args", None) else {}, default=str
                                ),
                            },
                        }
                    )

            outputs["content"] = _assistant_content(text_parts, reasoning)
            if tool_calls:
                outputs["tool_calls"] = tool_calls

        if last_event:
            if usage := extract_usage_from_response(last_event):
                llm_run.extra.setdefault("metadata", {})["usage_metadata"] = usage

        if first_token_time is not None:
            llm_run.extra.setdefault("metadata", {})["time_to_first_token"] = first_token_time - start_time

        if last_event and llm_request:
            llm_run.extra.setdefault("metadata", {})["llm_call_type"] = _determine_llm_call_type(
                llm_request, last_event
            )

        llm_run.end(outputs=outputs)
        try:
            patch()
        except Exception as e:
            logger.debug(f"Failed to patch LLM run: {e}")

    def _settle() -> None:
        if last_event is not None and not getattr(last_event, "partial", False):
            _finish()

    def _close() -> None:
        _settle()
        if llm_run.end_time is None:
            _capture_inputs_and_post()
            llm_run.end(error="Closed before the response completed")
            patch()

    try:
        with _with_stream("closers", _close), _with_stream("settlers", _settle):
            async with aclosing(wrapped(*args, **kwargs)) as agen:
                async for event in agen:
                    # Callbacks have run; llm_request now reflects the final request.
                    _capture_inputs_and_post()

                    is_partial = getattr(event, "partial", False)

                    if first_token_time is None and is_partial:
                        first_token_time = time.time()
                        try:
                            llm_run.add_event(
                                {
                                    "name": "new_token",
                                    "time": datetime.fromtimestamp(first_token_time, tz=timezone.utc).isoformat(),
                                }
                            )
                        except Exception as e:
                            logger.debug(f"Failed to add new_token event: {e}")

                    last_event = event
                    if hasattr(event, "content") and event.content is not None:
                        event_with_content = event
                    yield event
    except GeneratorExit:
        # ADK closes this generator when handling a complete response fails
        # downstream, for example when a tool raises.
        try:
            _close()
        except Exception as e:
            logger.debug(f"Failed to end LLM run on close: {e}")
        raise
    except BaseException as e:
        if llm_run.end_time is not None:
            raise
        # Record the run even if wrapped() raised before yielding.
        try:
            _capture_inputs_and_post()
        except Exception as capture_e:
            logger.debug(f"Failed to capture LLM inputs: {capture_e}")
        llm_run.end(error=str(e) or type(e).__name__)
        try:
            patch()
        except Exception as patch_e:
            logger.debug(f"Failed to patch LLM run on error: {patch_e}")
        raise
    _finish()


def create_traced_session_context(
    name: Optional[str] = None,
    project_name: Optional[str] = None,
    metadata: Optional[dict[str, Any]] = None,
    tags: Optional[list[str]] = None,
    inputs: Optional[dict[str, Any]] = None,
    address: Optional[AgentAddress] = None,
):
    """Create a trace context for manual session tracing."""
    config = get_tracing_config()
    # A destination given here replaces the configured one, so the two never
    # name both a project and an address.
    if project_name is None and address is None:
        project_name, address = config.get("project_name"), config.get("address")
    return trace(
        name=name or config.get("name") or TRACE_CHAIN_NAME,
        run_type="chain",
        inputs=inputs or {},
        project_name=project_name,
        address=address,
        tags=tags or config.get("tags"),
        metadata={**(config.get("metadata") or {}), **(metadata or {})},
    )
