"""Unit tests for Google ADK wrapper tracing with dummy agents."""

from __future__ import annotations

import asyncio
import json
from typing import Any
from unittest import mock

import pytest
from pydantic import Field

from langsmith import Client
from langsmith.integrations.google_adk import configure_google_adk
from langsmith.run_helpers import trace, tracing_context
from tests.unit_tests.test_run_helpers import _get_calls

APP_NAME = "test_app"
USER_ID = "test_user"
SESSION_ID = "test_session_123"
ROOT_TRACE_NAME = "unit_root"
PROJECT_NAME = "test_project"

LS_TEST_CLIENT_INFO = {
    "batch_ingest_config": {
        "use_multipart_endpoint": False,
        "scale_up_qsize_trigger": 1000,
        "scale_up_nthreads_limit": 16,
        "scale_down_nempty_trigger": 4,
        "size_limit": 100,
        "size_limit_bytes": 20971520,
    },
}


class EchoAgent:
    """Emit one final text event."""

    pass


class PipelineAgent:
    """Run sub agents sequentially."""

    pass


class ErrorAgent:
    """Raise an error from async generator body."""

    pass


def _build_dummy_agents():
    from google.adk.agents.base_agent import BaseAgent
    from google.adk.events.event import Event
    from google.genai import types

    class _EchoAgent(BaseAgent):
        output_text: str = Field(default="echo")

        async def _run_async_impl(self, ctx):
            yield Event(
                invocation_id=ctx.invocation_id,
                author=self.name,
                content=types.Content(
                    role="model",
                    parts=[types.Part(text=self.output_text)],
                ),
            )

    class _PipelineAgent(BaseAgent):
        async def _run_async_impl(self, ctx):
            for child in self.sub_agents:
                async for event in child.run_async(ctx):
                    yield event

    class _ErrorAgent(BaseAgent):
        async def _run_async_impl(self, ctx):
            if False:
                yield None
            raise RuntimeError("boom")

    return _EchoAgent, _PipelineAgent, _ErrorAgent


@pytest.fixture
def mock_ls_client() -> Client:
    mock_session = mock.MagicMock()
    return Client(session=mock_session, info=LS_TEST_CLIENT_INFO)


def _build_runner_sync(agent):
    from google.adk import runners, sessions

    session_service = sessions.InMemorySessionService()
    session_service.create_session_sync(app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID)
    return runners.Runner(
        agent=agent,
        app_name=APP_NAME,
        session_service=session_service,
    )


async def _build_runner_async(agent):
    from google.adk import runners, sessions

    session_service = sessions.InMemorySessionService()
    await session_service.create_session(app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID)
    return runners.Runner(
        agent=agent,
        app_name=APP_NAME,
        session_service=session_service,
    )


def _collect_runs(mock_ls_client: Client) -> list[dict[str, Any]]:
    runs_by_id: dict[str, dict[str, Any]] = {}
    for call in _get_calls(mock_ls_client, minimum=0):
        data = call.kwargs.get("data")
        if not isinstance(data, (bytes, bytearray)):
            continue
        try:
            payload = json.loads(data.decode("utf-8"))
        except Exception:
            continue
        for run in [*(payload.get("post") or []), *(payload.get("patch") or [])]:
            run_id = run.get("id")
            if run_id and run_id in runs_by_id:
                runs_by_id[run_id].update({k: v for k, v in run.items() if v is not None})
            elif run_id:
                runs_by_id[run_id] = run
    return list(runs_by_id.values())


def _find_run(runs: list[dict[str, Any]], name: str) -> dict[str, Any]:
    for run in runs:
        if run.get("name") == name:
            return run
    raise AssertionError(f"Run '{name}' not found. Present: {[r.get('name') for r in runs]}")


def _extract_response(events) -> str | None:
    for event in reversed(list(events)):
        if getattr(event, "is_final_response", lambda: False)():
            content = getattr(event, "content", None)
            if content and getattr(content, "parts", None):
                for part in content.parts:
                    if text := getattr(part, "text", None):
                        return text
    return None


async def _extract_response_async(events) -> str | None:
    all_events = [event async for event in events]
    for event in reversed(all_events):
        if getattr(event, "is_final_response", lambda: False)():
            content = getattr(event, "content", None)
            if content and getattr(content, "parts", None):
                for part in content.parts:
                    if text := getattr(part, "text", None):
                        return text
    return None


def _assert_required_ls_fields(run: dict[str, Any]) -> None:
    assert run.get("id"), run
    assert run.get("name"), run
    assert run.get("run_type"), run
    assert run.get("trace_id"), run
    assert run.get("dotted_order"), run
    assert run.get("start_time"), run
    assert run.get("end_time"), run
    metadata = (run.get("extra") or {}).get("metadata") or {}
    for key in ("ls_provider", "app_name", "user_id", "session_id"):
        assert metadata.get(key), (key, run)
    assert metadata.get("ls_integration") == "google-adk", run
    assert "ls_integration_version" in metadata, run


def _run_agent(
    mode: str,
    agent,
    mock_ls_client: Client,
    input_text: Any = "hello",
    metadata: dict[str, Any] | None = None,
    configured_metadata: dict[str, Any] | None = None,
):
    """Run ``agent`` on one message, or on each of a list of messages in one session.

    A message is text or a ``types.Content``. Returns the last response.
    """
    from google.genai import types

    configure_google_adk(name=ROOT_TRACE_NAME, project_name=PROJECT_NAME, metadata=configured_metadata)
    messages = [
        m if isinstance(m, types.Content) else types.Content(role="user", parts=[types.Part(text=m)])
        for m in (input_text if isinstance(input_text, list) else [input_text])
    ]

    with tracing_context(client=mock_ls_client, enabled=True, metadata=metadata):
        if mode == "sync":
            runner = _build_runner_sync(agent)
            for message in messages:
                response_text = _extract_response(
                    runner.run(user_id=USER_ID, session_id=SESSION_ID, new_message=message)
                )
        else:

            async def _run():
                runner = await _build_runner_async(agent)
                for message in messages:
                    response = await _extract_response_async(
                        runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=message)
                    )
                return response

            response_text = asyncio.run(_run())

    mock_ls_client.flush()
    return response_text, _collect_runs(mock_ls_client)


@pytest.mark.parametrize("mode", ["sync", "async"])
def test_simple_agent_sync_async_inputs_outputs_and_ls_fields(mode: str, mock_ls_client: Client):
    EchoCls, _, _ = _build_dummy_agents()
    response, runs = _run_agent(
        mode,
        EchoCls(name="echo_agent", description="Echo agent", output_text="echo-out"),
        mock_ls_client,
        input_text="hello",
    )

    root_run = _find_run(runs, ROOT_TRACE_NAME)
    child_run = _find_run(runs, "echo_agent")

    assert response == "echo-out"
    assert child_run.get("inputs", {}).get("input") == "hello"
    assert child_run.get("outputs", {}).get("output") == "echo-out"
    assert not root_run.get("error")
    assert not child_run.get("error")
    _assert_required_ls_fields(root_run)


@pytest.mark.parametrize("mode", ["sync", "async"])
def test_sequential_agent_sync_async_inputs_outputs_no_errors(mode: str, mock_ls_client: Client):
    EchoCls, PipelineCls, _ = _build_dummy_agents()
    pipeline = PipelineCls(
        name="pipeline",
        description="pipeline",
        sub_agents=[
            EchoCls(
                name="translator",
                description="translator",
                output_text="hello-en",
            ),
            EchoCls(
                name="summarizer",
                description="summarizer",
                output_text="summary",
            ),
        ],
    )

    _, runs = _run_agent(mode, pipeline, mock_ls_client, input_text="bonjour")

    root_run = _find_run(runs, ROOT_TRACE_NAME)
    pipeline_run = _find_run(runs, "pipeline")
    translator_run = _find_run(runs, "translator")
    summarizer_run = _find_run(runs, "summarizer")

    assert pipeline_run.get("parent_run_id") == root_run.get("id")
    assert translator_run.get("parent_run_id") == pipeline_run.get("id")
    assert summarizer_run.get("parent_run_id") == pipeline_run.get("id")

    assert translator_run.get("inputs", {}).get("input") == "bonjour"
    assert translator_run.get("outputs", {}).get("output") == "hello-en"
    assert summarizer_run.get("inputs", {}).get("input") == "hello-en"
    assert summarizer_run.get("outputs", {}).get("output") == "summary"

    for run in (root_run, pipeline_run, translator_run, summarizer_run):
        assert not run.get("error"), run


def _build_llm_agent_with_before_callback(injected_instruction: str):
    """Build an LlmAgent backed by a fake model with a before_model_callback.

    The callback mutates ``llm_request`` in place (as real ADK plugins do via
    ``llm_request.append_instructions(...)``) inside ``_call_llm_async``, after
    the LangSmith wrapper has already created the LLM run.
    """
    from google.adk.agents import LlmAgent
    from google.adk.models.base_llm import BaseLlm
    from google.adk.models.llm_response import LlmResponse
    from google.genai import types

    class _FakeLlm(BaseLlm):
        model: str = "fake-model"

        async def generate_content_async(self, llm_request, stream=False):
            # Echo the system instruction so we can confirm the model received it.
            sys_inst = ""
            if getattr(llm_request, "config", None):
                sys_inst = str(llm_request.config.system_instruction or "")
            yield LlmResponse(
                content=types.Content(
                    role="model",
                    parts=[types.Part(text=f"ok::{sys_inst}")],
                )
            )

    def _before_model(callback_context, llm_request):
        llm_request.append_instructions([injected_instruction])
        return None

    return LlmAgent(
        name="haiku_agent",
        model=_FakeLlm(),
        description="agent with before_model_callback",
        before_model_callback=_before_model,
    )


@pytest.mark.parametrize("mode", ["sync", "async"])
def test_before_model_callback_mutations_reflected_in_llm_inputs(mode: str, mock_ls_client: Client):
    """LLM run inputs must reflect before_model_callback mutations (LSDK-279).

    ADK runs before_model_callback inside ``_call_llm_async`` and lets it mutate
    ``llm_request`` in place. The wrapper must capture inputs *after* those
    callbacks run, otherwise injected instructions never appear in the trace.
    """
    injected = "Always respond in Haiku."
    agent = _build_llm_agent_with_before_callback(injected)

    response, runs = _run_agent(mode, agent, mock_ls_client, input_text="hi")

    # Sanity check: the model actually received the injected instruction.
    assert response is not None and injected in response

    llm_run = next((r for r in runs if r.get("run_type") == "llm"), None)
    assert llm_run is not None, f"No LLM run found. Present: {[r.get('name') for r in runs]}"

    messages = (llm_run.get("inputs") or {}).get("messages") or []
    system_text = " ".join(str(m.get("content") or "") for m in messages if m.get("role") == "system")
    assert injected in system_text, f"Injected instruction missing from LLM inputs. messages={messages}"


@pytest.mark.parametrize("mode", ["sync", "async"])
@pytest.mark.filterwarnings("ignore::pytest.PytestUnhandledThreadExceptionWarning")
def test_error_agent_sync_async_records_errors(mode: str, mock_ls_client: Client):
    _, _, ErrorCls = _build_dummy_agents()

    if mode == "async":
        with pytest.raises(RuntimeError, match="boom"):
            _run_agent(
                mode,
                ErrorCls(name="error_agent", description="error agent"),
                mock_ls_client,
                input_text="hello",
            )
        mock_ls_client.flush()
    else:
        # google-adk < 2.7 swallows the agent error inside Runner.run's
        # background thread; >= 2.7 (on Python 3.11+) re-raises it to the
        # caller. Either way the error must land on the trace.
        try:
            _run_agent(
                mode,
                ErrorCls(name="error_agent", description="error agent"),
                mock_ls_client,
                input_text="hello",
            )
        except RuntimeError as e:
            assert "boom" in str(e)

    runs = _collect_runs(mock_ls_client)
    assert any(run.get("error") for run in runs), runs
    assert any("boom" in (run.get("error") or "") for run in runs), runs


def test_wrap_tool_run_async_sets_tool_as_active_context(mock_ls_client: Client):
    """get_current_run_tree() inside a tool body must return the tool span."""
    from langsmith.integrations.google_adk._client import wrap_tool_run_async
    from langsmith.run_helpers import get_current_run_tree

    captured_run_id = None

    async def _fake_body(*args, **kwargs):
        nonlocal captured_run_id
        run = get_current_run_tree()
        if run:
            captured_run_id = str(run.id)
        return {"output": "ok"}

    class _FakeTool:
        name = "test_tool"

    async def _run():
        with tracing_context(client=mock_ls_client, enabled=True):
            with trace("parent", run_type="chain"):
                await wrap_tool_run_async(
                    wrapped=_fake_body,
                    instance=_FakeTool(),
                    args=({"query": "hello"},),
                    kwargs={},
                )

    asyncio.run(_run())
    mock_ls_client.flush()

    runs = _collect_runs(mock_ls_client)
    tool_run = _find_run(runs, "test_tool")

    assert captured_run_id is not None, "get_current_run_tree() returned None inside tool body"
    assert captured_run_id == tool_run["id"], (
        f"Expected active context inside tool to be the tool span ({tool_run['id']}), got {captured_run_id}"
    )


def _tool_call_request(*calls: tuple[str | None, str | None], name: str = "weather"):
    """Build an LlmRequest of one tool call and its response per (call, result) id."""
    from google.adk.models.llm_request import LlmRequest
    from google.genai import types

    contents = []
    for call_id, result_id in calls:
        contents.append(
            types.Content(
                role="model",
                parts=[types.Part(function_call=types.FunctionCall(id=call_id, name=name, args={"city": "Haifa"}))],
            )
        )
        contents.append(
            types.Content(
                role="user",
                parts=[
                    types.Part(function_response=types.FunctionResponse(id=result_id, name=name, response={"c": 29}))
                ],
            )
        )
    return LlmRequest(contents=contents)


def _call_and_result_ids(llm_request):
    from langsmith.integrations.google_adk._messages import (
        convert_llm_request_to_messages,
    )

    messages = convert_llm_request_to_messages(llm_request)
    return (
        [m["tool_calls"][0]["id"] for m in messages if m.get("tool_calls")],
        [m.get("tool_call_id") for m in messages if m["role"] == "tool"],
    )


def test_tool_messages_pair_with_the_ids_adk_assigned():
    """When ADK keeps its ids, a tool message carries the id of the call it answers."""
    calls, results = _call_and_result_ids(_tool_call_request(("adk-1111", "adk-1111"), ("adk-2222", "adk-2222")))

    assert calls == ["adk-1111", "adk-2222"]
    assert results == calls


def test_tool_messages_pair_when_adk_strips_its_ids():
    """The default Gemini path: ADK strips every ``adk-`` id before the request.

    Pinned to ADK's own stripping rather than a hand-built request, because this,
    not the branch above, is what a plain ``Gemini`` agent produces.
    """
    from google.adk.flows.llm_flows.functions import (
        generate_client_function_call_id,
        remove_client_function_call_id,
    )

    minted = [generate_client_function_call_id() for _ in range(2)]
    llm_request = _tool_call_request(*((call_id, call_id) for call_id in minted))
    for content in llm_request.contents:
        remove_client_function_call_id(content)

    calls, results = _call_and_result_ids(llm_request)

    assert all(call_id is None for call_id in _raw_part_ids(llm_request)), (
        "ADK no longer strips its ids; the fallback is no longer the primary path"
    )
    assert len(set(calls)) == 2, calls
    assert results == calls


@pytest.mark.parametrize("reverse_results", [False, True])
def test_parallel_results_reserve_provider_ids_before_pairing_stripped_ids(reverse_results):
    from google.adk.flows.llm_flows.functions import (
        generate_client_function_call_id,
        remove_client_function_call_id,
    )
    from google.adk.models.llm_request import LlmRequest
    from google.genai import types

    from langsmith.integrations.google_adk._messages import convert_llm_request_to_messages

    # ADK strips only the id it generated. The other call keeps its provider id.
    cities = [("call_tokyo", "Tokyo"), (generate_client_function_call_id(), "Paris")]
    calls = types.Content(
        role="model",
        parts=[
            types.Part(function_call=types.FunctionCall(id=cid, name="weather", args={"city": city}))
            for cid, city in cities
        ],
    )
    results = types.Content(
        role="user",
        parts=[
            types.Part(function_response=types.FunctionResponse(id=cid, name="weather", response={"city": city}))
            for cid, city in (cities[::-1] if reverse_results else cities)
        ],
    )
    for content in (calls, results):
        remove_client_function_call_id(content)

    assistant, *tools = convert_llm_request_to_messages(LlmRequest(contents=[calls, results]))
    assert [call["id"] for call in assistant["tool_calls"]] == ["call_tokyo", "ls-adk-0"]
    assert [(json.loads(t["content"])["city"], t["tool_call_id"]) for t in tools] == (
        [("Paris", "ls-adk-0"), ("Tokyo", "call_tokyo")]
        if reverse_results
        else [("Tokyo", "call_tokyo"), ("Paris", "ls-adk-0")]
    )


def _raw_part_ids(llm_request):
    ids = []
    for content in llm_request.contents:
        for part in content.parts:
            fc, fr = part.function_call, part.function_response
            ids.append(fc.id if fc else fr.id)
    return ids


@pytest.mark.parametrize(
    "ids, expected_calls, expected_results",
    [
        # A provider id on one side is carried over to the other.
        ([("call_abc", None)], ["call_abc"], ["call_abc"]),
        # Except the other way round: nothing links the two, so they stay apart.
        ([(None, "call_abc")], ["ls-adk-0"], ["call_abc"]),
        # A synthesised id must not collide with a real one.
        (
            [(None, None), ("call_0", "call_0")],
            ["ls-adk-0", "call_0"],
            ["ls-adk-0", "call_0"],
        ),
        # An answered call must not be re-paired with a later stripped result.
        (
            [("adk-1", "adk-1"), (None, None)],
            ["adk-1", "ls-adk-0"],
            ["adk-1", "ls-adk-0"],
        ),
    ],
    ids=["call-id-only", "result-id-only", "no-collision", "mixed-history"],
)
def test_partial_tool_call_ids(ids, expected_calls, expected_results):
    """An id present on one side only must not mis-pair the other."""
    calls, results = _call_and_result_ids(_tool_call_request(*ids))

    assert calls == expected_calls
    assert results == expected_results


def test_orphan_tool_result_gets_no_id():
    """A result with no call to answer gets no id rather than an invented one."""
    llm_request = _tool_call_request((None, None))
    llm_request.contents = [c for c in llm_request.contents if c.role != "model"]

    calls, results = _call_and_result_ids(llm_request)

    assert calls == []
    assert results == [None]


def _scripted_agent(name: str, script, **kwargs):
    """Build an LlmAgent whose model answers each request with ``script(llm_request)`` parts."""
    from google.adk.agents import LlmAgent
    from google.adk.models.base_llm import BaseLlm
    from google.adk.models.llm_response import LlmResponse
    from google.genai import types

    class _ScriptedLlm(BaseLlm):
        model: str = "scripted-model"

        async def generate_content_async(self, llm_request, stream=False):
            yield LlmResponse(content=types.Content(role="model", parts=script(llm_request)))

    return LlmAgent(name=name, model=_ScriptedLlm(), **kwargs)


def _tool(fn):
    """Give a tool function the runtime annotations older ADK releases require."""
    import typing

    fn.__annotations__ = typing.get_type_hints(fn)
    return fn


def _answered(llm_request) -> bool:
    last = llm_request.contents[-1]
    return any(part.function_response for part in last.parts or [])


def _call_part(name: str, **args):
    from google.genai import types

    return types.Part(function_call=types.FunctionCall(name=name, args=args))


def _text_part(text: str, thought: bool = False):
    from google.genai import types

    return types.Part(text=text, thought=thought or None)


def _llm_runs(runs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted((r for r in runs if r.get("run_type") == "llm"), key=lambda r: r["dotted_order"])


def _metadata(run: dict[str, Any]) -> dict[str, Any]:
    return (run.get("extra") or {}).get("metadata") or {}


@pytest.mark.parametrize("mode", ["sync", "async"])
def test_agent_tool_runs_are_subagents_spawned_by_their_calls(mode: str, mock_ls_client: Client):
    """Each AgentTool call is its own subagent conversation, anchored to the call that started it."""
    from google.adk.tools.agent_tool import AgentTool

    helper = _scripted_agent("helper", lambda req: [_text_part("helped")], description="helps")
    root = _scripted_agent(
        "coordinator",
        lambda req: (
            [_text_part("done")]
            if _answered(req)
            else [_call_part("helper", request="same"), _call_part("helper", request="same")]
        ),
        tools=[AgentTool(helper)],
    )

    response, runs = _run_agent(mode, root, mock_ls_client)

    assert response == "done"
    llm_runs = _llm_runs(runs)
    root_llm = [r for r in llm_runs if _metadata(r).get("ls_agent_type") == "root"]
    sub_llm = [r for r in llm_runs if _metadata(r).get("ls_agent_type") == "subagent"]
    assert len(root_llm) == 2 and len(sub_llm) == 2, [_metadata(r) for r in llm_runs]

    call_ids = [c["id"] for c in root_llm[0]["outputs"]["tool_calls"]]
    assert len(set(call_ids)) == 2
    replayed = root_llm[1]["inputs"]["messages"]
    assert [c["id"] for m in replayed for c in m.get("tool_calls") or []] == call_ids
    assert sorted(m["tool_call_id"] for m in replayed if m["role"] == "tool") == sorted(call_ids)

    assert {_metadata(r)["ls_spawned_by"] for r in sub_llm} == {f"c:root:t:{i}" for i in call_ids}
    assert len({_metadata(r)["conversation"] for r in sub_llm}) == 2
    assert {_metadata(r)["ls_subagent_type"] for r in sub_llm} == {"helper"}
    for run in root_llm:
        assert "conversation" not in _metadata(run) and "ls_spawned_by" not in _metadata(run)
        assert _metadata(run)["session_id"] == SESSION_ID

    assert len([r for r in runs if r.get("run_type") == "tool" and r["name"] == "helper"]) == 2


def test_every_tool_type_gets_one_span(mock_ls_client: Client):
    """Tools that override run_async are traced, and none is traced twice."""
    from google.adk.tools.base_tool import BaseTool
    from google.genai import types

    class _CustomTool(BaseTool):
        def _get_declaration(self):
            return types.FunctionDeclaration(name=self.name, description=self.description)

        async def run_async(self, *, args, tool_context):
            return {"custom": "ok"}

    def lookup(code: str) -> dict:
        """Look up a code."""
        return {"code": code}

    root = _scripted_agent(
        "agent",
        lambda req: [_text_part("done")] if _answered(req) else [_call_part("custom"), _call_part("lookup", code="x")],
        tools=[_CustomTool(name="custom", description="custom tool"), _tool(lookup)],
    )

    _, runs = _run_agent("async", root, mock_ls_client)

    tool_runs = [r for r in runs if r.get("run_type") == "tool"]
    assert sorted(r["name"] for r in tool_runs) == ["custom", "lookup"]
    assert {r["name"]: r["outputs"] for r in tool_runs}["custom"] == {"custom": "ok"}


def test_other_agents_turns_replay_as_their_own_messages(mock_ls_client: Client):
    """A later agent's input shows an earlier agent's turn as that assistant message, reasoning included."""
    from google.adk.agents import SequentialAgent

    first = _scripted_agent(
        "first", lambda req: [_text_part("thinking it over", thought=True), _text_part("first answer")]
    )
    second = _scripted_agent("second", lambda req: [_text_part("second answer")])
    pipeline = SequentialAgent(name="pipeline", sub_agents=[first, second])

    _, runs = _run_agent("async", pipeline, mock_ls_client, input_text="For context: question")

    first_llm, second_llm = _llm_runs(runs)
    expected = [
        {"type": "reasoning", "reasoning": "thinking it over"},
        {"type": "text", "text": "first answer"},
    ]
    assert first_llm["outputs"]["content"] == expected
    replayed = second_llm["inputs"]["messages"]
    assert [m["role"] for m in replayed if m["role"] != "system"] == ["user", "assistant"]
    assert replayed[-2]["content"] == "For context: question"
    assert replayed[-1]["content"] == expected


def test_llm_run_keeps_its_response_when_a_tool_raises(mock_ls_client: Client):
    """A tool error after the model responded must not drop the model's tool call."""

    def broken(code: str) -> dict:
        """Always fails."""
        raise RuntimeError("tool exploded")

    agent = _scripted_agent("agent", lambda req: [_call_part("broken", code="x")], tools=[_tool(broken)])

    with pytest.raises(RuntimeError, match="tool exploded"):
        _run_agent("async", agent, mock_ls_client)
    mock_ls_client.flush()
    runs = _collect_runs(mock_ls_client)

    (llm_run,) = _llm_runs(runs)
    assert not llm_run.get("error")
    assert [c["function"]["name"] for c in llm_run["outputs"]["tool_calls"]] == ["broken"]
    (tool_run,) = [r for r in runs if r.get("run_type") == "tool"]
    assert "tool exploded" in tool_run["error"]


@pytest.mark.parametrize("where", ["context", "configuration"])
def test_caller_classification_is_preserved(where: str, mock_ls_client: Client):
    """A runner a caller already classified keeps that classification."""
    agent = _scripted_agent("agent", lambda req: [_text_part("ok")])
    classification = {"ls_agent_type": "subagent"}

    _, runs = _run_agent(
        "async",
        agent,
        mock_ls_client,
        metadata=classification if where == "context" else None,
        configured_metadata=classification if where == "configuration" else None,
    )

    assert {_metadata(r).get("ls_agent_type") for r in runs} == {"subagent"}


def _adk_version() -> tuple[int, ...]:
    from google.adk import __version__

    return tuple(int(n) for n in __version__.split(".")[:2])


@pytest.mark.skipif(
    _adk_version() < (2, 5),
    reason="ADK before 2.5 deep-copies requests, so identical calls ADK filtered out are indistinguishable",
)
def test_calls_left_out_of_a_request_do_not_lend_their_ids(mock_ls_client: Client):
    """An identical call from an earlier turn ADK left out of the request keeps its own id."""

    def ping() -> dict:
        """Ping."""
        return {"ok": True}

    agent = _scripted_agent(
        "agent",
        lambda req: [_text_part("done")] if _answered(req) else [_call_part("ping")],
        tools=[_tool(ping)],
        include_contents="none",
    )

    _, runs = _run_agent("async", agent, mock_ls_client, input_text=["first", "second"])

    *_, second_call, second_answer = _llm_runs(runs)
    produced = second_call["outputs"]["tool_calls"][0]["id"]
    replayed = second_answer["inputs"]["messages"]
    assert [c["id"] for m in replayed for c in m.get("tool_calls") or []] == [produced]
    assert [m["tool_call_id"] for m in replayed if m["role"] == "tool"] == [produced]


def test_user_message_that_reads_like_a_relay_stays_a_user_message(mock_ls_client: Client):
    """When user input reads exactly like an agent's relayed turn, neither is relabeled."""
    from google.adk.agents import SequentialAgent
    from google.adk.events import Event
    from google.genai import types

    from langsmith.integrations.google_adk._messages import _relay_presenter

    answer = types.Content(role="model", parts=[_text_part("first answer")])
    relay = _relay_presenter()(Event(author="first", content=answer)).content
    first = _scripted_agent("first", lambda req: list(answer.parts))
    second = _scripted_agent("second", lambda req: [_text_part("second answer")])
    pipeline = SequentialAgent(name="pipeline", sub_agents=[first, second])

    _, runs = _run_agent("async", pipeline, mock_ls_client, input_text=types.Content(role="user", parts=relay.parts))

    replayed = _llm_runs(runs)[-1]["inputs"]["messages"]
    assert [m["role"] for m in replayed if m["role"] != "system"] == ["user", "user"]


def _open_runs(mock_ls_client: Client) -> list[str]:
    mock_ls_client.flush()
    runs = _collect_runs(mock_ls_client)
    assert runs
    return [r["name"] for r in runs if not r.get("end_time")]


def test_closing_a_runner_early_ends_its_runs_and_restores_context(mock_ls_client: Client):
    """Closing Runner.run_async early ends every run, however deeply nested, before aclose returns."""
    from contextlib import aclosing

    from google.adk.agents import SequentialAgent
    from google.genai import types

    from langsmith.run_helpers import get_current_run_tree

    agent = _scripted_agent("agent", lambda req: [_text_part("ok")])
    for level in range(4):
        agent = SequentialAgent(name=f"level_{level}", sub_agents=[agent])
    configure_google_adk(name=ROOT_TRACE_NAME, project_name=PROJECT_NAME)

    async def _run():
        runner = await _build_runner_async(agent)
        message = types.Content(role="user", parts=[types.Part(text="hi")])
        async with aclosing(runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=message)) as agen:
            await anext(agen)
        return get_current_run_tree(), _open_runs(mock_ls_client)

    with tracing_context(client=mock_ls_client, enabled=True):
        assert asyncio.run(_run()) == (None, [])


async def _aclose(stream) -> None:
    """Close a runner stream, allowing the exception group google-adk 2.5 raises closing a ParallelAgent."""
    try:
        await stream.aclose()
    except BaseException as e:
        leaves, pending = [], [e]
        while pending:
            group = pending.pop()
            if type(group).__name__ == "BaseExceptionGroup":
                pending.extend(group.exceptions)
            else:
                leaves.append(group)
        if leaves == [e] or not all(isinstance(leaf, GeneratorExit) for leaf in leaves):
            raise


def _forwarder_agent():
    """Build an agent that forwards another runner's events without closing that runner."""
    from google.adk import runners, sessions
    from google.adk.agents.base_agent import BaseAgent
    from google.genai import types

    inner = _scripted_agent("inner", lambda req: [_text_part("inner answer")])

    class _Forwarder(BaseAgent):
        async def _run_async_impl(self, ctx):
            service = sessions.InMemorySessionService()
            await service.create_session(app_name=APP_NAME, user_id=USER_ID, session_id="inner")
            runner = runners.Runner(agent=inner, app_name=APP_NAME, session_service=service)
            message = types.Content(role="user", parts=[types.Part(text="go")])
            async for event in runner.run_async(user_id=USER_ID, session_id="inner", new_message=message):
                yield event

    return _Forwarder(name="forwarder")


@pytest.mark.parametrize("driver", ["finished", "parked"])
def test_closing_a_runner_ends_a_runner_its_agent_forwards(mock_ls_client: Client, driver: str):
    """Closing a stream ends the runs of a runner its agent was forwarding, root included.

    The task that advanced the stream has either finished or is still alive
    waiting on something else when another task closes the stream.
    """
    from google.genai import types

    configure_google_adk(name=ROOT_TRACE_NAME, project_name=PROJECT_NAME)

    async def _run():
        runner = await _build_runner_async(_forwarder_agent())
        message = types.Content(role="user", parts=[types.Part(text="hi")])
        advanced, parked = asyncio.Event(), asyncio.Event()
        with tracing_context(client=mock_ls_client, enabled=True):
            stream = runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=message)

            async def advance():
                await anext(stream)
                advanced.set()
                if driver == "parked":
                    await parked.wait()

            advancing = asyncio.create_task(advance())
            await advanced.wait()
            if driver == "finished":
                await advancing
            await stream.aclose()
            still_open = _open_runs(mock_ls_client)
            parked.set()
            await advancing
            return still_open

    assert asyncio.run(_run()) == []


def test_closing_a_runner_early_ends_a_tool_still_running(mock_ls_client: Client):
    """A tool still running in a parallel branch when the stream closes has its span ended, even if it goes on."""
    from google.adk.agents import LlmAgent, ParallelAgent
    from google.adk.models.base_llm import BaseLlm
    from google.adk.models.llm_response import LlmResponse
    from google.genai import types

    entered, release = asyncio.Event(), asyncio.Event()

    async def wait(code: str) -> dict:
        """Waits for a while."""
        entered.set()
        await release.wait()
        return {"code": code}

    class _AfterToolLlm(BaseLlm):
        model: str = "after-tool-model"

        async def generate_content_async(self, llm_request, stream=False):
            await entered.wait()
            yield LlmResponse(content=types.Content(role="model", parts=[_text_part("fast")]))

    slow = _scripted_agent(
        "slow",
        lambda req: [_text_part("slow")] if _answered(req) else [_call_part("wait", code="x")],
        tools=[_tool(wait)],
    )
    fast = LlmAgent(name="fast", model=_AfterToolLlm())
    configure_google_adk(name=ROOT_TRACE_NAME, project_name=PROJECT_NAME)

    async def _run():
        runner = await _build_runner_async(ParallelAgent(name="both", sub_agents=[slow, fast]))
        message = types.Content(role="user", parts=[types.Part(text="hi")])
        with tracing_context(client=mock_ls_client, enabled=True):
            stream = runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=message)
            while (await anext(stream)).author != "fast":
                pass
            await _aclose(stream)
            still_open = _open_runs(mock_ls_client)
            release.set()
            await asyncio.sleep(0.5)
            return still_open, _open_runs(mock_ls_client)

    assert asyncio.run(_run()) == ([], [])


def test_closing_a_runner_early_with_tracing_disabled_sends_nothing(mock_ls_client: Client):
    """Ending runs on early close respects disabled tracing."""
    from google.genai import types

    configure_google_adk(name=ROOT_TRACE_NAME, project_name=PROJECT_NAME)

    async def _run():
        runner = await _build_runner_async(_forwarder_agent())
        message = types.Content(role="user", parts=[types.Part(text="hi")])
        with tracing_context(client=mock_ls_client, enabled=False):
            stream = runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=message)
            await asyncio.create_task(anext(stream))
            await stream.aclose()

    asyncio.run(_run())
    mock_ls_client.flush()
    assert _get_calls(mock_ls_client, minimum=0) == []


@pytest.mark.parametrize("started_by", ["tool", "callback"])
@pytest.mark.parametrize("parent", ["finishes", "is closed early"])
def test_a_runner_left_running_in_the_background_is_not_ended_with_its_parent(
    mock_ls_client: Client, started_by: str, parent: str
):
    """A runner started in a task of its own keeps its runs open, without errors, until it finishes."""
    from google.adk import runners, sessions
    from google.adk.agents import LlmAgent
    from google.adk.models.base_llm import BaseLlm
    from google.adk.models.llm_response import LlmResponse
    from google.genai import types

    entered, release = asyncio.Event(), asyncio.Event()

    class _GatedLlm(BaseLlm):
        model: str = "gated-model"

        async def generate_content_async(self, llm_request, stream=False):
            entered.set()
            await release.wait()
            yield LlmResponse(content=types.Content(role="model", parts=[_text_part("child worked")]))

    child = LlmAgent(name="child", model=_GatedLlm())
    background: list[asyncio.Task] = []

    async def start_child(task: str) -> dict:
        """Start the child in the background."""
        service = sessions.InMemorySessionService()
        await service.create_session(app_name=APP_NAME, user_id=USER_ID, session_id="child")
        runner = runners.Runner(agent=child, app_name=APP_NAME, session_service=service)
        message = types.Content(role="user", parts=[types.Part(text=task)])
        stream = runner.run_async(user_id=USER_ID, session_id="child", new_message=message)
        background.append(asyncio.create_task(_extract_response_async(stream)))
        await entered.wait()
        return {"started": True}

    async def start_child_first(callback_context):
        await start_child("work")

    if started_by == "tool":
        root = _scripted_agent(
            "root",
            lambda req: [_text_part("started")] if _answered(req) else [_call_part("start_child", task="work")],
            tools=[_tool(start_child)],
        )
    else:
        root = _scripted_agent("root", lambda req: [_text_part("started")], before_agent_callback=start_child_first)
    configure_google_adk(name=ROOT_TRACE_NAME, project_name=PROJECT_NAME)

    async def _run():
        runner = await _build_runner_async(root)
        message = types.Content(role="user", parts=[types.Part(text="hi")])
        with tracing_context(client=mock_ls_client, enabled=True):
            stream = runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=message)
            if parent == "finishes":
                await _extract_response_async(stream)
            else:
                async for _ in stream:
                    if entered.is_set():
                        break
                await stream.aclose()
            release.set()
            return await background[0]

    assert asyncio.run(_run()) == "child worked"
    mock_ls_client.flush()
    runs = _collect_runs(mock_ls_client)
    child_runs = [
        r
        for r in runs
        if r.get("name") == "child" or r.get("run_type") == "llm" and "child worked" in json.dumps(r.get("outputs"))
    ]
    assert len(child_runs) == 2
    assert [r.get("error") for r in child_runs] == [None, None]
    assert all(r.get("end_time") for r in child_runs)


def test_a_tool_run_in_the_background_is_not_ended_with_its_parent(mock_ls_client: Client):
    """A tool a callback runs in a task of its own keeps its span open until it returns, after its parent closes early."""
    from google.adk.tools.function_tool import FunctionTool
    from google.genai import types

    release = asyncio.Event()
    background: list[asyncio.Task] = []

    async def bg_tool(x: int) -> dict:
        """Work in the background."""
        await release.wait()
        return {"bg": "done"}

    async def start_tool(callback_context):
        background.append(asyncio.create_task(FunctionTool(bg_tool).run_async(args={"x": 1}, tool_context=None)))

    root = _scripted_agent("root", lambda req: [_text_part("first")], before_agent_callback=start_tool)
    configure_google_adk(name=ROOT_TRACE_NAME, project_name=PROJECT_NAME)

    async def _run():
        runner = await _build_runner_async(root)
        message = types.Content(role="user", parts=[types.Part(text="hi")])
        with tracing_context(client=mock_ls_client, enabled=True):
            stream = runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=message)
            await anext(stream)
            await _aclose(stream)
            release.set()
            return await asyncio.wait_for(background[0], 5)

    assert asyncio.run(_run()) == {"bg": "done"}
    mock_ls_client.flush()
    [tool_run] = [r for r in _collect_runs(mock_ls_client) if r.get("name") == "bg_tool"]
    assert tool_run.get("error") is None
    assert tool_run.get("outputs") == {"bg": "done"}


def test_a_tool_running_itself_in_the_background_gets_a_second_span(mock_ls_client: Client):
    """A second run of the dispatched tool's own instance, started from inside it, is traced separately."""
    from google.adk.tools.function_tool import FunctionTool
    from google.genai import types

    entered = asyncio.Event()
    background: list[asyncio.Task] = []

    async def echo(text: str) -> dict:
        """Echo the text, once more in the background."""
        if text == "outer":
            background.append(asyncio.create_task(tool.run_async(args={"text": "inner"}, tool_context=None)))
            await entered.wait()
        else:
            entered.set()
        return {"echo": text}

    tool = FunctionTool(_tool(echo))
    root = _scripted_agent(
        "root",
        lambda req: [_text_part("done")] if _answered(req) else [_call_part("echo", text="outer")],
        tools=[tool],
    )
    configure_google_adk(name=ROOT_TRACE_NAME, project_name=PROJECT_NAME)

    async def _run():
        runner = await _build_runner_async(root)
        message = types.Content(role="user", parts=[types.Part(text="hi")])
        with tracing_context(client=mock_ls_client, enabled=True):
            await _extract_response_async(runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=message))
            return await asyncio.wait_for(background[0], 5)

    assert asyncio.run(_run()) == {"echo": "inner"}
    mock_ls_client.flush()
    tool_runs = [r for r in _collect_runs(mock_ls_client) if r.get("run_type") == "tool"]
    assert sorted(r["inputs"]["text"] for r in tool_runs) == ["inner", "outer"]
    assert sorted(r["outputs"]["echo"] for r in tool_runs) == ["inner", "outer"]


def test_a_tool_run_with_tracing_turned_off_sends_nothing(mock_ls_client: Client):
    """A tool run inside the tool under ``tracing_context(enabled=False)`` gets no span."""
    from google.adk.tools.function_tool import FunctionTool
    from google.genai import types

    async def echo(text: str) -> dict:
        """Echo the text, once more untraced."""
        if text == "outer":
            with tracing_context(enabled=False):
                await tool.run_async(args={"text": "secret"}, tool_context=None)
        return {"echo": text}

    tool = FunctionTool(_tool(echo))
    root = _scripted_agent(
        "root",
        lambda req: [_text_part("done")] if _answered(req) else [_call_part("echo", text="outer")],
        tools=[tool],
    )
    configure_google_adk(name=ROOT_TRACE_NAME, project_name=PROJECT_NAME)

    async def _run():
        runner = await _build_runner_async(root)
        message = types.Content(role="user", parts=[types.Part(text="hi")])
        with tracing_context(client=mock_ls_client, enabled=True):
            return await _extract_response_async(
                runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=message)
            )

    assert asyncio.run(_run()) == "done"
    mock_ls_client.flush()
    runs = _collect_runs(mock_ls_client)
    assert [r["inputs"]["text"] for r in runs if r.get("run_type") == "tool"] == ["outer"]
    assert "secret" not in json.dumps(runs, default=str)


def test_a_loop_that_exits_leaves_no_runs_open(mock_ls_client: Client):
    """Draining a runner whose LoopAgent subagent calls ``exit_loop`` ends every run."""
    from google.adk.agents import LoopAgent
    from google.adk.tools import exit_loop
    from google.genai import types

    worker = _scripted_agent(
        "worker",
        lambda req: [_text_part("done")] if _answered(req) else [_call_part("exit_loop")],
        tools=[exit_loop],
    )
    configure_google_adk(name=ROOT_TRACE_NAME, project_name=PROJECT_NAME)

    async def _run():
        runner = await _build_runner_async(LoopAgent(name="loop", sub_agents=[worker], max_iterations=3))
        message = types.Content(role="user", parts=[types.Part(text="hi")])
        with tracing_context(client=mock_ls_client, enabled=True):
            async for _ in runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=message):
                pass
            return _open_runs(mock_ls_client)

    assert asyncio.run(_run()) == []
    [llm_run] = [r for r in _collect_runs(mock_ls_client) if r.get("run_type") == "llm"]
    assert llm_run.get("error") is None
    assert llm_run["outputs"]["tool_calls"][0]["function"]["name"] == "exit_loop"


def test_cancelled_tools_end_their_spans(mock_ls_client: Client):
    """A tool cancelled while running still ends its span, with an error."""
    started = asyncio.Event()

    async def slow(code: str) -> dict:
        """Takes a while."""
        started.set()
        await asyncio.sleep(60)
        return {"code": code}

    agent = _scripted_agent("agent", lambda req: [_call_part("slow", code="x")], tools=[_tool(slow)])

    async def _run():
        from google.genai import types

        configure_google_adk(name=ROOT_TRACE_NAME, project_name=PROJECT_NAME)
        runner = await _build_runner_async(agent)
        message = types.Content(role="user", parts=[types.Part(text="hi")])
        events = runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=message)
        consumer = asyncio.ensure_future(_extract_response_async(events))
        await started.wait()
        consumer.cancel()
        with pytest.raises(asyncio.CancelledError):
            await consumer

    with tracing_context(client=mock_ls_client, enabled=True):
        asyncio.run(_run())
    mock_ls_client.flush()

    (tool_run,) = [r for r in _collect_runs(mock_ls_client) if r.get("run_type") == "tool"]
    assert tool_run.get("end_time") and tool_run.get("error")


def test_thought_signature_parts_are_not_reasoning():
    """A thought part with only a signature, or empty text, adds no reasoning or text."""
    from google.adk.models.llm_request import LlmRequest
    from google.genai import types

    from langsmith.integrations.google_adk._messages import convert_llm_request_to_messages

    request = LlmRequest(
        contents=[
            types.Content(role="user", parts=[types.Part(text="hi")]),
            types.Content(
                role="model",
                parts=[
                    types.Part(thought=True, thought_signature=b"sig"),
                    types.Part(thought=True, text=""),
                    _text_part("hello"),
                ],
            ),
        ]
    )

    assert convert_llm_request_to_messages(request)[-1] == {"role": "assistant", "content": "hello"}


def _session_event(author: str, *parts):
    from google.adk.events import Event
    from google.genai import types

    role = "user" if author == "user" else "model"
    return Event(author=author, content=types.Content(role=role, parts=list(parts)))


def _messages_for(contents, session_events, agent_name="agent", transient=None):
    from google.adk.models.llm_request import LlmRequest

    from langsmith.integrations.google_adk._messages import convert_llm_request_to_messages

    request = LlmRequest(contents=[c.model_copy(deep=True) for c in contents])
    return convert_llm_request_to_messages(
        request, session_events=session_events, agent_name=agent_name, transient_contents=transient
    )


def test_results_out_of_call_order_keep_their_calls_ids():
    """Identical calls answered out of order keep their own ids and their results still point at them."""
    from google.genai import types

    def call(call_id):
        return types.Part(function_call=types.FunctionCall(id=call_id, name="ping", args={}))

    def result(call_id, value):
        return types.Part(function_response=types.FunctionResponse(id=call_id, name="ping", response={"r": value}))

    session = [
        _session_event("agent", call("adk-old")),
        _session_event("user", result("adk-old", "old")),
        _session_event("agent", call("adk-a"), call("adk-b")),
        _session_event("user", result("adk-b", "b"), result("adk-a", "a")),
    ]
    stripped = [
        types.Content(role="model", parts=[_call_part("ping"), _call_part("ping")]),
        types.Content(
            role="user",
            parts=[
                types.Part(function_response=types.FunctionResponse(name="ping", response={"r": "b"})),
                types.Part(function_response=types.FunctionResponse(name="ping", response={"r": "a"})),
            ],
        ),
    ]

    messages = _messages_for(stripped, session)

    assert [c["id"] for m in messages for c in m.get("tool_calls") or []] == ["adk-a", "adk-b"]
    assert [m["tool_call_id"] for m in messages if m["role"] == "tool"] == ["adk-b", "adk-a"]


@pytest.mark.parametrize(
    "case",
    [
        "one relay, two sources",
        "two relays, one source",
        "caller context copying a relay, two sources",
        "caller context copying a relay, one source",
    ],
)
def test_relays_pair_only_with_matching_sources(case: str):
    """Caller-supplied context is never a relay, and a relay is restored only when sources and relays pair up."""
    from google.genai import types

    from langsmith.integrations.google_adk._messages import _relay_presenter

    def answer(reasoning):
        return _session_event("first", _text_part(reasoning, thought=True), _text_part("same answer"))

    sources = [answer("r")] if case.endswith("one source") else [answer("old reasoning"), answer("new reasoning")]
    present = _relay_presenter()
    if any(present(source).content != present(sources[0]).content for source in sources):
        pytest.skip("this ADK release quotes reasoning in relays, so the sources differ")
    relay = types.Content(role="user", parts=present(sources[-1]).content.parts)
    copied = case.startswith("caller context")
    contents = [relay, relay] if copied or case == "two relays, one source" else [relay]
    transient = [relay] if copied else None

    messages = _messages_for(contents, [_session_event("user", types.Part(text="go")), *sources], "second", transient)

    restored = [m["role"] == "assistant" for m in messages]
    assert restored == (
        [False, True] if case == "caller context copying a relay, one source" else [False] * len(contents)
    )


def test_closing_a_runner_from_another_task_keeps_that_tasks_context(mock_ls_client: Client):
    """Closing a stream another task advanced leaves the closing task's tracing context alone."""
    from google.genai import types

    from langsmith.run_helpers import get_tracing_context

    agent = _scripted_agent("agent", lambda req: [_text_part("ok")])
    configure_google_adk(name=ROOT_TRACE_NAME, project_name=PROJECT_NAME)

    async def _run():
        runner = await _build_runner_async(agent)
        message = types.Content(role="user", parts=[types.Part(text="hi")])
        with tracing_context(client=mock_ls_client, enabled=True, metadata={"tag": "starter"}):
            stream = runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=message)
            await asyncio.create_task(anext(stream))
        with tracing_context(client=mock_ls_client, enabled=True, metadata={"tag": "closer"}):
            await stream.aclose()
            return get_tracing_context()["metadata"], _open_runs(mock_ls_client)

    assert asyncio.run(_run()) == ({"tag": "closer"}, [])


def test_runner_inside_a_traced_helper_in_a_tool_is_a_subagent(mock_ls_client: Client):
    """A runner a tool starts through its own traced helper is still a subagent of that call."""
    from google.adk import runners, sessions
    from google.genai import types

    from langsmith.run_helpers import traceable

    inner = _scripted_agent("inner", lambda req: [_text_part("inner answer")])

    @traceable
    async def ask(question: str) -> str:
        service = sessions.InMemorySessionService()
        await service.create_session(app_name=APP_NAME, user_id=USER_ID, session_id="inner")
        runner = runners.Runner(agent=inner, app_name=APP_NAME, session_service=service)
        message = types.Content(role="user", parts=[types.Part(text=question)])
        return await _extract_response_async(runner.run_async(user_id=USER_ID, session_id="inner", new_message=message))

    async def ask_inner(question: str) -> dict:
        """Ask the inner agent."""
        return {"answer": await ask(question)}

    root = _scripted_agent(
        "outer",
        lambda req: [_text_part("done")] if _answered(req) else [_call_part("ask_inner", question="Q?")],
        tools=[_tool(ask_inner)],
    )

    _, runs = _run_agent("async", root, mock_ls_client)

    (inner_llm,) = [r for r in _llm_runs(runs) if r["inputs"]["messages"][-1].get("content") == "Q?"]
    metadata = _metadata(inner_llm)
    assert metadata["ls_agent_type"] == "subagent"
    assert metadata["ls_spawned_by"].startswith("c:root:t:")


def test_runs_on_one_runner_for_different_sessions_get_their_own_traces(mock_ls_client: Client):
    """An async run started while a sync run's events are still being read gets its own root."""
    from google.adk import runners, sessions
    from google.genai import types

    agent = _scripted_agent("agent", lambda req: [_text_part("ok")])
    configure_google_adk(name=ROOT_TRACE_NAME, project_name=PROJECT_NAME)
    service = sessions.InMemorySessionService()
    for session_id in ("sync-session", "async-session"):
        service.create_session_sync(app_name=APP_NAME, user_id=USER_ID, session_id=session_id)
    runner = runners.Runner(agent=agent, app_name=APP_NAME, session_service=service)
    message = types.Content(role="user", parts=[types.Part(text="hi")])

    with tracing_context(client=mock_ls_client, enabled=True):
        sync_events = runner.run(user_id=USER_ID, session_id="sync-session", new_message=message)
        next(sync_events)
        asyncio.run(
            _extract_response_async(runner.run_async(user_id=USER_ID, session_id="async-session", new_message=message))
        )
        list(sync_events)
    mock_ls_client.flush()

    roots = [r for r in _collect_runs(mock_ls_client) if r["name"] == ROOT_TRACE_NAME]
    assert sorted(_metadata(r)["session_id"] for r in roots) == ["async-session", "sync-session"]
    assert all(not r.get("parent_run_id") for r in roots)


def test_a_sync_run_paused_in_its_model_does_not_adopt_another_sessions_run(mock_ls_client: Client):
    """An async run on another session, started while a sync run waits on its model, gets its own root."""
    import threading

    from google.adk import runners, sessions
    from google.genai import types

    entered, finished = threading.Event(), threading.Event()
    calls = []

    def script(req):
        calls.append(req)
        if len(calls) == 1:
            entered.set()
            finished.wait(10)
        return [_text_part("ok")]

    agent = _scripted_agent("agent", script)
    configure_google_adk(name=ROOT_TRACE_NAME, project_name=PROJECT_NAME)
    service = sessions.InMemorySessionService()
    for session_id in ("sync-session", "async-session"):
        service.create_session_sync(app_name=APP_NAME, user_id=USER_ID, session_id=session_id)
    runner = runners.Runner(agent=agent, app_name=APP_NAME, session_service=service)
    message = types.Content(role="user", parts=[types.Part(text="hi")])

    def other_session():
        entered.wait(10)
        try:
            with tracing_context(client=mock_ls_client, enabled=True):
                stream = runner.run_async(user_id=USER_ID, session_id="async-session", new_message=message)
                asyncio.run(_extract_response_async(stream))
        finally:
            finished.set()

    thread = threading.Thread(target=other_session)
    thread.start()
    with tracing_context(client=mock_ls_client, enabled=True):
        list(runner.run(user_id=USER_ID, session_id="sync-session", new_message=message))
    thread.join(10)
    mock_ls_client.flush()

    roots = [r for r in _collect_runs(mock_ls_client) if r["name"] == ROOT_TRACE_NAME]
    assert sorted(_metadata(r)["session_id"] for r in roots) == ["async-session", "sync-session"]
    assert all(not r.get("parent_run_id") for r in roots)


def test_caller_context_a_callback_changed_is_kept_as_sent():
    """When caller context can't be found as sent, a lookalike entry keeps its own attachment."""
    from google.genai import types

    from langsmith.integrations.google_adk._messages import _relay_presenter

    def with_file(uri):
        return types.Part(file_data=types.FileData(file_uri=uri, mime_type="text/plain"))

    source = _session_event("first", _text_part("see file"), with_file("gs://agent/file"))
    relay = types.Content(role="user", parts=_relay_presenter()(source).content.parts)
    changed = relay.model_copy(deep=True)
    for part in changed.parts:
        if part.file_data:
            part.file_data.file_uri = "gs://caller/file"

    messages = _messages_for(
        [changed, relay], [_session_event("user", types.Part(text="go")), source], "second", [relay]
    )

    assert [m["role"] for m in messages] == ["user", "user"]
    assert "gs://caller/file" in json.dumps(messages[0]) and "gs://agent/file" in json.dumps(messages[1])


@pytest.mark.skipif(
    _adk_version() < (2, 5),
    reason="ADK 1.x itself leaves the model stream to be closed later, with or without tracing",
)
def test_closing_an_untraced_stream_closes_the_model_stream(mock_ls_client: Client):
    """With tracing off inside a trace, closing the runner still closes the model's stream first."""
    from google.adk.agents import LlmAgent
    from google.adk.agents.run_config import RunConfig, StreamingMode
    from google.adk.models.base_llm import BaseLlm
    from google.adk.models.llm_response import LlmResponse
    from google.genai import types

    cleaned = []

    class _StreamingLlm(BaseLlm):
        model: str = "streaming-model"

        async def generate_content_async(self, llm_request, stream=False):
            try:
                yield LlmResponse(content=types.Content(role="model", parts=[_text_part("par")]), partial=True)
                await asyncio.sleep(0)
                yield LlmResponse(content=types.Content(role="model", parts=[_text_part("partial")]))
            finally:
                await asyncio.sleep(0.05)
                cleaned.append(True)

    configure_google_adk(name=ROOT_TRACE_NAME, project_name=PROJECT_NAME)

    async def _run():
        runner = await _build_runner_async(LlmAgent(name="root", model=_StreamingLlm()))
        message = types.Content(role="user", parts=[types.Part(text="hi")])
        with tracing_context(client=mock_ls_client, enabled=True), trace("request"):
            with tracing_context(enabled=False):
                stream = runner.run_async(
                    user_id=USER_ID,
                    session_id=SESSION_ID,
                    new_message=message,
                    run_config=RunConfig(streaming_mode=StreamingMode.SSE),
                )
                await anext(stream)
                await stream.aclose()
                return list(cleaned)

    assert asyncio.run(_run()) == [True]


def test_local_tracing_keeps_spans_without_sending_them(mock_ls_client: Client):
    """Under ``tracing_context(enabled="local")``, LLM and tool spans join the local tree but are not sent."""
    from google.adk.tools.function_tool import FunctionTool
    from google.genai import types

    def echo(text: str) -> dict:
        """Echo the text."""
        return {"echo": text}

    root = _scripted_agent(
        "root",
        lambda req: [_text_part("done")] if _answered(req) else [_call_part("echo", text="hi")],
        tools=[FunctionTool(_tool(echo))],
    )
    configure_google_adk(name=ROOT_TRACE_NAME, project_name=PROJECT_NAME)

    async def _run():
        runner = await _build_runner_async(root)
        message = types.Content(role="user", parts=[types.Part(text="hi")])
        with tracing_context(client=mock_ls_client, enabled="local"), trace("request") as request:
            answer = await _extract_response_async(
                runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=message)
            )
        return answer, request

    answer, request = asyncio.run(_run())
    assert answer == "done"
    kinds, pending = [], [request]
    while pending:
        run = pending.pop()
        kinds.append(run.run_type)
        pending.extend(run.child_runs)
    assert "tool" in kinds and "llm" in kinds
    mock_ls_client.flush()
    assert _collect_runs(mock_ls_client) == []
