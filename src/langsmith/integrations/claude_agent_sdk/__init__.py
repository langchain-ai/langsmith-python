"""LangSmith integration for Claude Agent SDK.

This module provides automatic tracing for the Claude Agent SDK by instrumenting
`ClaudeSDKClient` and injecting hooks to trace all tool calls.

Instrumentation is applied **in place** on the original ``ClaudeSDKClient`` class
so that callers who imported the class *before* ``configure_claude_agent_sdk()``
was called still get traced.
"""

import logging
from typing import Optional

from langsmith.address import AgentAddress

from ._client import instrument_claude_client, instrument_sdk_mcp_tool
from ._config import set_tracing_config

logger = logging.getLogger(__name__)

__all__ = ["configure_claude_agent_sdk"]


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
