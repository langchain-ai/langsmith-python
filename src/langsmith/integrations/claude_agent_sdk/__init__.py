"""LangSmith integration for Claude Agent SDK.

There are two ways to turn on tracing. Both need LangSmith tracing enabled as
usual (e.g. ``LANGSMITH_TRACING=true``).

``configure_claude_agent_sdk()`` traces every ``ClaudeSDKClient`` created after
the call, in the whole process. It sets the defaults for all traces (name,
project, metadata, tags, hook output capture). It is also the only way to give
trace context to in-process MCP tool handlers, for tools created after the call.

``trace_claude_agent_sdk_client(client)`` traces one client. Call it before the
client connects. Other clients stay untraced. It sets the root run name,
metadata and thread for that client only.

Using both is supported:

- Every client created after ``configure_claude_agent_sdk()`` is traced, opted
  in or not.
- A client passed to ``trace_claude_agent_sdk_client()`` uses the name and
  thread given there, when given, instead of the defaults. Its metadata is
  merged into the defaults and wins on matching keys.
- The project, tags and hook output capture can only be set with
  ``configure_claude_agent_sdk()``. They apply to every traced client, whichever
  of the two calls came first.
"""

import logging
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Optional, TypeVar

from langsmith.address import AgentAddress

from ._client import initialize_client_tracing, instrument_claude_client, instrument_sdk_mcp_tool
from ._config import set_tracing_config

logger = logging.getLogger(__name__)

if TYPE_CHECKING:
    from claude_agent_sdk import ClaudeSDKClient

_ClientT = TypeVar("_ClientT", bound="ClaudeSDKClient")

__all__ = ["configure_claude_agent_sdk", "trace_claude_agent_sdk_client"]


def configure_claude_agent_sdk(
    name: Optional[str] = None,
    project_name: Optional[str] = None,
    metadata: Optional[dict] = None,
    tags: Optional[list[str]] = None,
    address: Optional[AgentAddress] = None,
    capture_hook_outputs: bool = False,
) -> bool:
    """Enable LangSmith tracing for the Claude Agent SDK by patching entry points.

    This function instruments the Claude Agent SDK to automatically trace:
    - Chain runs for each conversation stream (via `ClaudeSDKClient`)
    - Model runs for each assistant turn
    - All tool calls including built-in tools, external MCP tools, and SDK MCP tools

    Tool tracing is implemented via `PreToolUse` and `PostToolUse` hooks.

    To trace only some clients, use ``trace_claude_agent_sdk_client()``
    instead. See the module docstring for how the two work together.

    The class is patched **in place**, so references obtained via
    ``from claude_agent_sdk import ClaudeSDKClient`` before this call
    will still be instrumented.

    Args:
        name: Name of the root trace.
        project_name: LangSmith project to trace to.
        address: An `AgentAddress` to trace to instead of a project;
            cannot be combined with `project_name`.
        metadata: Metadata to associate with all traces.
        tags: Tags to associate with all traces.
        capture_hook_outputs: Add the text your own hooks give Claude
            (`additionalContext`, or the message of a hook that blocks) to
            the trace, as a `hooks` list of `{"name", "output"}`. Hooks tied to a tool call go on its tool
            run, `PreToolUse` in the inputs and `PostToolUse` in the
            outputs. The others go on the root run: in the inputs when they
            fire before the response (`UserPromptSubmit`, `SessionStart`,
            ...), in the outputs otherwise (`Stop`, ...). The text
            is read from the session transcript, so a tool run is then
            uploaded when the agent's next turn starts instead of as the tool
            finishes (at the end of the response for a subagent's tools).
            Off by default.

    Returns:
        `True` if configuration was successful, `False` otherwise.

    Example:
        >>> from langsmith.integrations.claude_agent_sdk import (
        ...     configure_claude_agent_sdk,
        ... )
        >>> configure_claude_agent_sdk(project_name="my-project", tags=["production"])  # doctest: +SKIP
        >>> # Now use claude_agent_sdk as normal - tracing is automatic
    """
    try:
        import claude_agent_sdk  # type: ignore[import-not-found]
    except ImportError:
        logger.warning("Claude Agent SDK not installed.")
        return False

    if not hasattr(claude_agent_sdk, "ClaudeSDKClient"):
        logger.warning("Claude Agent SDK missing ClaudeSDKClient.")
        return False

    set_tracing_config(
        name=name,
        project_name=project_name,
        address=address,
        metadata=metadata,
        tags=tags,
        capture_hook_outputs=capture_hook_outputs,
    )

    instrument_claude_client(claude_agent_sdk.ClaudeSDKClient)

    # Patch SdkMcpTool so that tool handlers are lazily wrapped with
    # run-context propagation, regardless of import order.
    sdk_mcp_tool_cls = getattr(claude_agent_sdk, "SdkMcpTool", None)
    if sdk_mcp_tool_cls:
        instrument_sdk_mcp_tool(sdk_mcp_tool_cls)

    return True


def trace_claude_agent_sdk_client(
    client: _ClientT,
    *,
    name: Optional[str] = None,
    metadata: Optional[Mapping[str, Any]] = None,
    thread_id: Optional[str] = None,
) -> _ClientT:
    """Opt one Claude Agent SDK client into LangSmith tracing before connecting.

    Use one client per conversation; different clients can run concurrently.
    Works with both ``receive_messages()`` and ``receive_response()``. Enable
    LangSmith tracing as usual (e.g. ``LANGSMITH_TRACING=true``). Tool calls
    are traced via hooks. See the module docstring for how this works with
    ``configure_claude_agent_sdk()``, which traces every client.

    Args:
        client: The disconnected Claude SDK client to instrument in place.
        name: Override the root run name for this client.
        metadata: Add metadata for this client, overriding matching defaults.
        thread_id: Override the LangSmith thread used to group this client's
            runs. Sets both ``thread_id`` and ``session_id`` metadata because
            LangSmith checks ``session_id`` first. The original Claude session
            ID is recorded as ``claude_session_id`` when a result arrives.
            If omitted or ``None``, grouping continues to use the Claude session ID.
            An empty string is not allowed.

    Returns:
        The same client. Settings not supplied use the usual defaults.

    Example:
        ```python
        from claude_agent_sdk import ClaudeSDKClient
        from langsmith.integrations.claude_agent_sdk import trace_claude_agent_sdk_client


        async def chat(prompt: str, conversation_id: str) -> None:
            client = trace_claude_agent_sdk_client(
                ClaudeSDKClient(), name="Support chat", metadata={"channel": "web"}, thread_id=conversation_id
            )
            async with client:
                await client.query(prompt)
                async for message in client.receive_response():
                    print(message)
        ```
    """
    try:
        from claude_agent_sdk import ClaudeSDKClient
    except ImportError as exc:
        raise ImportError("trace_claude_agent_sdk_client() requires the Claude Agent SDK (claude-agent-sdk).") from exc

    if client._transport is not None:
        raise ValueError("Call trace_claude_agent_sdk_client() before connecting the client.")
    if thread_id is not None and not thread_id:
        raise ValueError("thread_id must not be empty.")
    instrument_claude_client(ClaudeSDKClient, trace_all=False)
    initialize_client_tracing(client)
    client._ls_trace_options = (name, dict(metadata or {}), thread_id)  # type: ignore[attr-defined]
    return client
