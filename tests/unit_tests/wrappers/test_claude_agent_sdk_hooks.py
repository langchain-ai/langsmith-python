"""Unit tests for Claude Agent SDK hooks."""

import asyncio
import sys
from unittest.mock import MagicMock

import pytest

from langsmith.integrations.claude_agent_sdk import _hooks as _hooks_module
from langsmith.integrations.claude_agent_sdk._config import set_tracing_config
from langsmith.integrations.claude_agent_sdk._hooks import (
    clear_active_tool_runs,
    get_subagent_run_by_tool_id,
    post_tool_use_failure_hook,
    post_tool_use_hook,
    pre_tool_use_hook,
    subagent_start_hook,
    subagent_stop_hook,
)
from langsmith.run_trees import RunTree

ERROR_MSG = "Exit code 1\ncat: /nonexistent: No such file or directory"


@pytest.fixture(autouse=True)
def _clear_state():
    """Reset default hook state between tests."""

    def _reset():
        _hooks_module._default_session.active_tool_runs.clear()
        _hooks_module._default_session.subagent_runs.clear()
        _hooks_module._default_session.pending_agent_tools.clear()
        _hooks_module._default_session.agent_to_tool_mapping.clear()
        _hooks_module._default_session.ended_subagent_runs.clear()
        _hooks_module._default_session.subagent_transcript_paths.clear()
        _hooks_module._default_session.main_transcript_path = None
        _hooks_module._default_session.root_run = None
        _hooks_module._default_session.held_tool_runs.clear()
        set_tracing_config()

    _reset()
    yield
    _reset()


def _make_parent_run() -> RunTree:
    """Create a detached RunTree suitable for parenting child runs."""
    return RunTree(name="test-parent", run_type="chain", client=MagicMock())


class TestToolUseSuccessFlow:
    """PreToolUse creates a child run; PostToolUse ends it with output."""

    @pytest.fixture(autouse=True)
    def _set_parent(self):
        from langsmith.integrations.claude_agent_sdk import _tools

        _tools.set_parent_run_tree(_make_parent_run())
        yield
        _tools.clear_parent_run_tree()

    def test_success_flow(self):
        asyncio.run(
            pre_tool_use_hook(
                {"tool_name": "Bash", "tool_input": {"command": "echo hi"}},
                "tu_1",
                MagicMock(),
            )
        )

        assert "tu_1" in _hooks_module._default_session.active_tool_runs
        tool_run, _ = _hooks_module._default_session.active_tool_runs["tu_1"]
        assert tool_run.name == "Bash"
        assert tool_run.run_type == "tool"
        assert tool_run.inputs == {"input": {"command": "echo hi"}}
        assert tool_run.extra["metadata"]["tool_call_id"] == "tu_1"

        asyncio.run(
            post_tool_use_hook(
                {
                    "tool_name": "Bash",
                    "tool_response": {"output": "hi", "is_error": False},
                },
                "tu_1",
                MagicMock(),
            )
        )

        assert "tu_1" not in _hooks_module._default_session.active_tool_runs
        assert tool_run.outputs == {"output": "hi", "is_error": False}
        assert tool_run.error is None


class TestToolUseFailureFlow:
    """PreToolUse creates a child run; PostToolUseFailure marks it as errored."""

    @pytest.fixture(autouse=True)
    def _set_parent(self):
        from langsmith.integrations.claude_agent_sdk import _tools

        _tools.set_parent_run_tree(_make_parent_run())
        yield
        _tools.clear_parent_run_tree()

    def test_failure_flow(self):
        asyncio.run(
            pre_tool_use_hook(
                {
                    "tool_name": "Bash",
                    "tool_input": {"command": "cat /nonexistent"},
                },
                "tu_2",
                MagicMock(),
            )
        )

        assert "tu_2" in _hooks_module._default_session.active_tool_runs

        asyncio.run(
            post_tool_use_failure_hook(
                {"tool_name": "Bash", "error": ERROR_MSG},
                "tu_2",
                MagicMock(),
            )
        )

        assert "tu_2" not in _hooks_module._default_session.active_tool_runs


class TestInjectTracingHooks:
    def test_injects_all_hooks(self):
        from langsmith.integrations.claude_agent_sdk._client import (
            _inject_tracing_hooks,
        )

        options = MagicMock()
        options.hooks = None

        original_module = sys.modules.get("claude_agent_sdk")
        mock_module = MagicMock()
        sys.modules["claude_agent_sdk"] = mock_module
        try:
            _inject_tracing_hooks(options)
        finally:
            if original_module is not None:
                sys.modules["claude_agent_sdk"] = original_module
            else:
                sys.modules.pop("claude_agent_sdk", None)

        for event in (
            "PreToolUse",
            "PostToolUse",
            "PostToolUseFailure",
            "SubagentStart",
            "SubagentStop",
        ):
            assert event in options.hooks
            assert len(options.hooks[event]) == 1


class TestSubagentFlow:
    """Test subagent start/stop hooks and tool nesting."""

    @pytest.fixture(autouse=True)
    def _set_parent(self):
        from langsmith.integrations.claude_agent_sdk import _tools

        _tools.set_parent_run_tree(_make_parent_run())
        yield
        _tools.clear_parent_run_tree()

    def test_subagent_nested_under_agent_tool(self):
        """Subagent run should be nested under the Agent tool run."""
        # PreToolUse for the Agent tool
        asyncio.run(
            pre_tool_use_hook(
                {"tool_name": "Agent", "tool_input": {"agent": "foo"}},
                "tool_1",
                MagicMock(),
            )
        )

        assert "tool_1" in _hooks_module._default_session.active_tool_runs
        agent_tool_run, _ = _hooks_module._default_session.active_tool_runs["tool_1"]
        assert agent_tool_run.name == "Agent"

        # The Agent tool_use_id should be pending
        assert "tool_1" in _hooks_module._default_session.pending_agent_tools

        # SubagentStart — note: SDK passes a different tool_use_id
        asyncio.run(
            subagent_start_hook(
                {"agent_id": "agent_123", "agent_type": "foo"},
                "sdk_internal_session_id",  # NOT tool_1
                MagicMock(),
            )
        )

        # Subagent run should exist and be nested under Agent tool
        assert "agent_123" in _hooks_module._default_session.subagent_runs
        subagent_run = _hooks_module._default_session.subagent_runs["agent_123"]
        assert subagent_run.name == "foo"
        assert subagent_run.run_type == "chain"
        assert subagent_run.parent_run_id == agent_tool_run.id

        # Inputs should come from the Agent tool's input
        assert subagent_run.inputs == {"agent": "foo"}

        # Mappings should be set
        assert _hooks_module._default_session.agent_to_tool_mapping["agent_123"] == "tool_1"
        assert get_subagent_run_by_tool_id("tool_1") == subagent_run

        # Pending should be consumed
        assert "tool_1" not in _hooks_module._default_session.pending_agent_tools

    def test_tool_inside_subagent_nests_under_subagent(self):
        """Tools inside a subagent should nest under the subagent run."""
        # Set up: Agent tool call + subagent start
        asyncio.run(
            pre_tool_use_hook(
                {"tool_name": "Agent", "tool_input": {"agent": "foo"}},
                "tool_1",
                MagicMock(),
            )
        )
        asyncio.run(
            subagent_start_hook(
                {"agent_id": "agent_123", "agent_type": "foo"},
                "sdk_session_id",
                MagicMock(),
            )
        )

        # Tool inside subagent — agent_id identifies the subagent
        asyncio.run(
            pre_tool_use_hook(
                {
                    "tool_name": "Bash",
                    "tool_input": {"command": "ls"},
                    "agent_id": "agent_123",
                },
                "tool_2",
                MagicMock(),
            )
        )

        assert "tool_2" in _hooks_module._default_session.active_tool_runs
        tool_run, _ = _hooks_module._default_session.active_tool_runs["tool_2"]
        assert tool_run.name == "Bash"
        assert tool_run.parent_run_id == _hooks_module._default_session.subagent_runs["agent_123"].id

    def test_subagent_findable_after_stop(self):
        """Subagent run is still findable via tool_use_id after SubagentStop."""
        asyncio.run(
            pre_tool_use_hook(
                {"tool_name": "Agent", "tool_input": {}},
                "tool_1",
                MagicMock(),
            )
        )
        asyncio.run(
            subagent_start_hook(
                {"agent_id": "a1", "agent_type": "foo"},
                "sdk_1",
                MagicMock(),
            )
        )

        run = _hooks_module._default_session.subagent_runs["a1"]
        assert get_subagent_run_by_tool_id("tool_1") is run

        # After SubagentStop, the run is stashed but still findable
        asyncio.run(
            subagent_stop_hook(
                {"agent_id": "a1", "agent_type": "foo"},
                "sdk_1",
                MagicMock(),
            )
        )
        assert "a1" not in _hooks_module._default_session.subagent_runs
        assert get_subagent_run_by_tool_id("tool_1") is run

    def test_subagent_stop_and_post_tool_use_set_outputs(self):
        """SubagentStop + PostToolUse should set outputs on both runs."""
        # Agent tool call
        asyncio.run(
            pre_tool_use_hook(
                {"tool_name": "Agent", "tool_input": {"agent": "foo"}},
                "tool_1",
                MagicMock(),
            )
        )
        # Subagent start
        asyncio.run(
            subagent_start_hook(
                {"agent_id": "agent_123", "agent_type": "foo"},
                "sdk_session_id",
                MagicMock(),
            )
        )
        subagent_run = _hooks_module._default_session.subagent_runs["agent_123"]

        # Subagent stop — run should be stashed, not ended yet
        asyncio.run(
            subagent_stop_hook(
                {"agent_id": "agent_123", "agent_type": "foo"},
                "sdk_session_id",
                MagicMock(),
            )
        )

        assert "agent_123" not in _hooks_module._default_session.subagent_runs
        assert "tool_1" in _hooks_module._default_session.ended_subagent_runs
        assert _hooks_module._default_session.ended_subagent_runs["tool_1"] is subagent_run
        assert subagent_run.end_time is None

        # PostToolUse for Agent — sets outputs on subagent but doesn't end it
        asyncio.run(
            post_tool_use_hook(
                {
                    "tool_name": "Agent",
                    "tool_response": {"output": "bar"},
                },
                "tool_1",
                MagicMock(),
            )
        )

        # Agent tool run should be ended
        assert "tool_1" not in _hooks_module._default_session.active_tool_runs

        # Subagent outputs should be set but run not yet ended
        assert subagent_run.outputs == {"output": "bar"}
        assert subagent_run.end_time is None

        # Subagent can still be found for LLM nesting
        assert get_subagent_run_by_tool_id("tool_1") is subagent_run

        # clear_active_tool_runs finalises everything
        clear_active_tool_runs()
        assert subagent_run.end_time is not None
        assert len(_hooks_module._default_session.ended_subagent_runs) == 0


class TestTranscriptPathCapture:
    """Pre-tool-use hook captures transcript_path from BaseHookInput."""

    @pytest.fixture(autouse=True)
    def _set_parent(self):
        from langsmith.integrations.claude_agent_sdk import _tools

        _tools.set_parent_run_tree(_make_parent_run())
        yield
        _tools.clear_parent_run_tree()

    def test_captures_transcript_path_from_first_hook(self):
        assert _hooks_module._default_session.main_transcript_path is None

        asyncio.run(
            pre_tool_use_hook(
                {
                    "tool_name": "Bash",
                    "tool_input": {"command": "echo hi"},
                    "transcript_path": "/tmp/sessions/abc.jsonl",
                },
                "tu_1",
                MagicMock(),
            )
        )

        assert _hooks_module._default_session.main_transcript_path == "/tmp/sessions/abc.jsonl"

    def test_does_not_overwrite_on_subsequent_hooks(self):
        # Seed the default session's transcript path so the "first writer wins"
        # guard in pre_tool_use_hook kicks in.
        _hooks_module._default_session.main_transcript_path = "/first/path.jsonl"

        asyncio.run(
            pre_tool_use_hook(
                {
                    "tool_name": "Bash",
                    "tool_input": {},
                    "transcript_path": "/second/path.jsonl",
                },
                "tu_2",
                MagicMock(),
            )
        )

        assert _hooks_module._default_session.main_transcript_path == "/first/path.jsonl"

    def test_clear_active_tool_runs_resets_transcript_path(self):
        _hooks_module._default_session.main_transcript_path = "/some/path.jsonl"
        clear_active_tool_runs()
        assert _hooks_module._default_session.main_transcript_path is None


class TestReadLLMTurnsFromTranscript:
    """Unit tests for read_llm_turns_from_transcript."""

    def test_extracts_final_entries_only(self, tmp_path):
        from langsmith.integrations.claude_agent_sdk._usage import (
            read_llm_turns_from_transcript,
        )

        transcript = tmp_path / "session.jsonl"
        import json

        lines = [
            # Initial user prompt
            {
                "type": "user",
                "message": {"content": "echo hello"},
            },
            # Partial (streaming) — stop_reason null
            {
                "type": "assistant",
                "message": {
                    "id": "msg_001",
                    "model": "claude-haiku-4-5-20251001",
                    "content": [{"type": "text", "text": "Thinking..."}],
                    "stop_reason": None,
                    "usage": {"input_tokens": 100, "output_tokens": 3},
                },
                "timestamp": "2025-01-01T00:00:00.000Z",
            },
            # Final — stop_reason set
            {
                "type": "assistant",
                "message": {
                    "id": "msg_001",
                    "model": "claude-haiku-4-5-20251001",
                    "content": [
                        {
                            "type": "tool_use",
                            "id": "tu_1",
                            "name": "Bash",
                            "input": {"command": "echo hello"},
                        },
                    ],
                    "stop_reason": "tool_use",
                    "usage": {"input_tokens": 100, "output_tokens": 42},
                },
                "timestamp": "2025-01-01T00:00:01.000Z",
            },
            # User message (tool result)
            {
                "type": "user",
                "message": {
                    "content": [
                        {
                            "type": "tool_result",
                            "tool_use_id": "tu_1",
                            "content": "hello",
                        },
                    ]
                },
            },
            # Second turn — partial
            {
                "type": "assistant",
                "message": {
                    "id": "msg_002",
                    "model": "claude-haiku-4-5-20251001",
                    "content": [{"type": "text", "text": "d"}],
                    "stop_reason": None,
                    "usage": {"input_tokens": 150, "output_tokens": 1},
                },
                "timestamp": "2025-01-01T00:00:02.000Z",
            },
            # Second turn — final
            {
                "type": "assistant",
                "message": {
                    "id": "msg_002",
                    "model": "claude-haiku-4-5-20251001",
                    "content": [{"type": "text", "text": "done"}],
                    "stop_reason": "end_turn",
                    "usage": {"input_tokens": 150, "output_tokens": 5},
                },
                "timestamp": "2025-01-01T00:00:03.000Z",
            },
        ]
        transcript.write_text("\n".join(json.dumps(entry) for entry in lines))

        turns = read_llm_turns_from_transcript(str(transcript))

        assert len(turns) == 2

        assert turns[0]["message_id"] == "msg_001"
        assert turns[0]["stop_reason"] == "tool_use"
        assert turns[0]["usage"]["output_tokens"] == 42
        # First turn should see only the initial user prompt
        assert turns[0]["input_messages"] == [
            {"role": "user", "content": "echo hello"},
        ]

        assert turns[1]["message_id"] == "msg_002"
        assert turns[1]["stop_reason"] == "end_turn"
        assert turns[1]["content"] == [{"type": "text", "text": "done"}]
        # Second turn should see full conversation history
        assert turns[1]["input_messages"] == [
            {"role": "user", "content": "echo hello"},
            {
                "role": "assistant",
                "content": [
                    {
                        "type": "tool_use",
                        "id": "tu_1",
                        "name": "Bash",
                        "input": {"command": "echo hello"},
                    },
                ],
            },
            {"role": "tool", "content": "hello", "tool_call_id": "tu_1"},
        ]

    def test_empty_file(self, tmp_path):
        from langsmith.integrations.claude_agent_sdk._usage import (
            read_llm_turns_from_transcript,
        )

        transcript = tmp_path / "empty.jsonl"
        transcript.write_text("")
        assert read_llm_turns_from_transcript(str(transcript)) == []

    def test_missing_file(self):
        from langsmith.integrations.claude_agent_sdk._usage import (
            read_llm_turns_from_transcript,
        )

        assert read_llm_turns_from_transcript("/nonexistent/path.jsonl") == []


def _hook_entry(event, text, tool_use_id=None, **attachment):
    """A transcript entry as the Claude CLI saves a hook's additionalContext."""
    return {
        "type": "attachment",
        "attachment": {
            "type": "hook_additional_context",
            "content": [text],
            "hookEvent": event,
            "toolUseID": tool_use_id or "hook-1",
            **attachment,
        },
    }


class TestReadHookOutputsFromTranscript:
    def _read(self, tmp_path, entries, **kwargs):
        from langsmith.integrations.claude_agent_sdk._usage import (
            read_hook_outputs_from_transcript,
        )

        return read_hook_outputs_from_transcript(_write_transcript(tmp_path / "t.jsonl", entries), **kwargs)

    def test_reads_each_hook_with_its_event_and_tool_call(self, tmp_path):
        hooks = self._read(
            tmp_path,
            [
                {"type": "user", "message": {"content": "hi"}},
                _hook_entry("UserPromptSubmit", "answer in French"),
                {"type": "assistant", "message": {"id": "m1", "content": []}},
                # Older CLI versions only carry "hookName", as "<event>:<tool>".
                {
                    "type": "attachment",
                    "attachment": {
                        "type": "hook_additional_context",
                        "content": "be careful",
                        "hookName": "PreToolUse:Bash",
                        "toolUseID": "toolu_1",
                    },
                },
                {
                    "type": "attachment",
                    "attachment": {
                        "type": "async_hook_response",
                        "hookEvent": "PostToolUse",
                        "hookName": "PostToolUse:Edit",
                        "response": {"hookSpecificOutput": {"additionalContext": "lint passed"}},
                    },
                },
                # A hook that blocked (exit code 2): Claude gets its message.
                {
                    "type": "attachment",
                    "attachment": {
                        "type": "hook_blocking_error",
                        "hookEvent": "PostToolUse",
                        "hookName": "PostToolUse:Bash",
                        "toolUseID": "toolu_1",
                        "blockingError": {"blockingError": "[lint.sh]: 2 errors\n", "command": "lint.sh"},
                    },
                },
                # A hook that failed without blocking: Claude gets nothing.
                {
                    "type": "attachment",
                    "attachment": {
                        "type": "hook_non_blocking_error",
                        "hookEvent": "PreToolUse",
                        "toolUseID": "toolu_1",
                        "stderr": "boom",
                    },
                },
                # Not hook context: skipped, never raised on.
                {"type": "attachment", "attachment": {"type": "hook_blocking_error", "hookEvent": "Stop"}},
                {"type": "attachment", "attachment": {"type": "date", "date": "2026-01-01"}},
                {"type": "attachment", "attachment": {"type": "hook_additional_context", "content": [3, ""]}},
                {"type": "attachment", "attachment": "garbage"},
                ["not", "an", "entry"],
            ],
        )

        assert hooks == [
            {"name": "UserPromptSubmit", "output": "answer in French", "tool_use_id": "hook-1"},
            {"name": "PreToolUse", "output": "be careful", "tool_use_id": "toolu_1"},
            # The CLI saves no tool call id on an async hook's answer.
            {"name": "PostToolUse", "output": "lint passed", "tool_use_id": None},
            {"name": "PostToolUse", "output": "[lint.sh]: 2 errors\n", "tool_use_id": "toolu_1"},
        ]

    def test_last_prompt_only_drops_earlier_prompts(self, tmp_path):
        entries = [
            _hook_entry("SessionStart", "on branch main"),
            {"type": "user", "message": {"content": "first"}},
            _hook_entry("UserPromptSubmit", "context 1"),
            {"type": "user", "message": {"content": [{"type": "text", "text": "second"}]}},
            _hook_entry("UserPromptSubmit", "context 2"),
            # A tool result and a CLI-injected note are not new prompts.
            {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": "toolu_2"}]}},
            {"type": "user", "isMeta": True, "message": {"content": "note"}},
            _hook_entry("PostToolUse", "post 2", "toolu_2"),
        ]

        assert [h["output"] for h in self._read(tmp_path, entries, last_prompt_only=True)] == ["context 2", "post 2"]
        assert len(self._read(tmp_path, entries)) == 4
        # Hooks that ran before the first prompt belong to it.
        assert [h["output"] for h in self._read(tmp_path, entries[:3], last_prompt_only=True)] == [
            "on branch main",
            "context 1",
        ]

    def test_notes_added_mid_turn_do_not_start_a_new_prompt(self, tmp_path):
        # An interrupt marker and a compaction summary are `user` entries that
        # look like prompts but carry the `promptId` of the turn they are in.
        entries = [
            {"type": "user", "promptId": "p1", "message": {"content": "first"}},
            _hook_entry("UserPromptSubmit", "context 1"),
            {"type": "assistant", "message": {"id": "m1", "content": []}},
            _hook_entry("Stop", "stop 1"),
            # A resumed session runs SessionStart again, ahead of the next prompt.
            _hook_entry("SessionStart", "resumed"),
            {"type": "user", "promptId": "p2", "message": {"content": "second"}},
            _hook_entry("UserPromptSubmit", "context 2"),
            {"type": "user", "promptId": "p2", "message": {"content": [{"type": "tool_result", "tool_use_id": "t"}]}},
            _hook_entry("PostToolUse", "post 2", "t"),
            {"type": "user", "promptId": "p2", "isCompactSummary": True, "message": {"content": "This session is..."}},
            {
                "type": "user",
                "promptId": "p2",
                "message": {"content": [{"type": "text", "text": "[Request interrupted by user]"}]},
            },
        ]

        assert [h["output"] for h in self._read(tmp_path, entries, last_prompt_only=True)] == [
            "resumed",
            "context 2",
            "post 2",
        ]

    def test_prompt_queued_while_a_tool_runs_does_not_split_the_response(self, tmp_path):
        # query() was called again mid-tool: the tool result is saved with the
        # id of the queued prompt, ahead of that prompt's own entry.
        entries = [
            {"type": "user", "promptId": "p1", "message": {"content": "first"}},
            _hook_entry("UserPromptSubmit", "context 1"),
            _hook_entry("PreToolUse", "pre 1", "t"),
            {"type": "user", "promptId": "p2", "message": {"content": [{"type": "tool_result", "tool_use_id": "t"}]}},
            _hook_entry("PostToolUse", "post 1", "t"),
            {"type": "assistant", "message": {"id": "m1", "content": []}},
        ]
        queued = [
            {"type": "user", "promptId": "p2", "message": {"content": "second"}},
            _hook_entry("UserPromptSubmit", "context 2"),
        ]

        def outputs(transcript):
            return [h["output"] for h in self._read(tmp_path, transcript, last_prompt_only=True)]

        assert outputs(entries) == ["context 1", "pre 1", "post 1"]
        assert outputs(entries + queued) == ["context 2"]

        def of_response(transcript, *message_ids):
            hooks = self._read(tmp_path, transcript, last_prompt_only=True, message_ids=set(message_ids))
            return [h["output"] for h in hooks]

        answered = queued + [{"type": "assistant", "message": {"id": "m2", "content": []}}, _hook_entry("Stop", "stop")]
        # The queued prompt is answered by another response: not this one's.
        assert of_response(entries + answered, "m1") == ["context 1", "pre 1", "post 1"]
        # The CLI folded it into the same response: its hooks and the later ones are kept.
        assert of_response(entries + answered, "m1", "m2") == ["context 1", "pre 1", "post 1", "context 2", "stop"]

    def test_session_start_is_not_repeated_on_later_prompts(self, tmp_path):
        # The usual layout: SessionStart is saved right after the first prompt.
        entries = [
            {"type": "user", "promptId": "p1", "message": {"content": "first"}},
            _hook_entry("SessionStart", "on branch main"),
            {"type": "assistant", "message": {"id": "m1", "content": []}},
            {"type": "user", "promptId": "p2", "message": {"content": "second"}},
            {"type": "assistant", "message": {"id": "m2", "content": []}},
        ]

        assert [h["output"] for h in self._read(tmp_path, entries[:3], last_prompt_only=True)] == ["on branch main"]
        assert self._read(tmp_path, entries, last_prompt_only=True) == []

    def test_missing_file(self):
        from langsmith.integrations.claude_agent_sdk._usage import (
            read_hook_outputs_from_transcript,
        )

        assert read_hook_outputs_from_transcript("/nonexistent/t.jsonl") == []

    def test_reads_plain_text_blocks_saved_outside_attachments(self, tmp_path):
        # Shell hooks that exit 2 with plain text, as Claude Code 2.1 saves them.
        def refused(tool_use_id, text, **entry):
            content = [{"type": "tool_result", "tool_use_id": tool_use_id, "is_error": True, "content": text}]
            return {"type": "user", "promptId": "p1", "message": {"content": content}, **entry}

        hook_decision = {"decision": "reject", "source": "hook", "reasonCode": "hook:PreToolUse"}
        entries = [
            {"type": "user", "promptId": "p1", "message": {"content": "prompt"}},
            _hook_entry("UserPromptSubmit", "context"),
            {"type": "assistant", "message": {"id": "m1", "content": []}},
            # Older CLIs only set ``toolDenialKind``.
            refused("t1", "PreToolUse:Bash hook error: [check.sh]: no", toolDenialKind="permission-rule"),
            refused(
                "t2",
                "PreToolUse:Bash hook error: [check.sh]: never",
                toolDenialKind="permission-rule",
                permissionDecision=hook_decision,
            ),
            # Not refused by a hook: a rule, and a tool that failed with that text.
            refused("t3", "Permission to use Bash has been denied.", toolDenialKind="permission-rule"),
            refused("t4", "PreToolUse:Bash hook error: printed by the tool itself"),
            # The note is part of the prompt: the hooks before it are kept.
            {"type": "user", "isMeta": True, "message": {"content": "Stop hook feedback:\n[check.sh]: say more\n"}},
            # Summaries also list hooks that failed without blocking.
            {
                "type": "system",
                "subtype": "stop_hook_summary",
                "hookErrors": ["[check.sh]: say more", "Failed with non-blocking status code: noise"],
            },
        ]

        assert self._read(tmp_path, entries, last_prompt_only=True) == [
            {"name": "UserPromptSubmit", "output": "context", "tool_use_id": "hook-1"},
            {"name": "PreToolUse", "output": "PreToolUse:Bash hook error: [check.sh]: no", "tool_use_id": "t1"},
            {"name": "PreToolUse", "output": "PreToolUse:Bash hook error: [check.sh]: never", "tool_use_id": "t2"},
            {"name": "Stop", "output": "[check.sh]: say more\n", "tool_use_id": None},
        ]

    def test_read_new_tool_hooks_reads_each_line_once(self, tmp_path):
        import json

        from langsmith.integrations.claude_agent_sdk._usage import read_new_tool_hooks

        def refused(tool_use_id):
            content = [{"type": "tool_result", "tool_use_id": tool_use_id, "content": "PreToolUse:Bash hook error: no"}]
            return {"type": "user", "message": {"content": content}, "toolDenialKind": "permission-rule"}

        entries = [
            {"type": "user", "promptId": "p1", "message": {"content": "prompt"}},
            _hook_entry("UserPromptSubmit", "prompt context"),
            {"type": "attachment", "attachment": {"type": "async_hook_response", "hookEvent": "PostToolUse"}},
            {"type": "assistant", "message": {"id": "m1", "content": [{"type": "text", "text": "attachment"}]}},
            _hook_entry("PreToolUse", "pre 1", "t1"),
            _hook_entry("PostToolUse", "post 1", "t1"),
            {"type": "user", "promptId": "p2", "message": {"content": "a later prompt changes nothing"}},
            refused("t2"),
            _hook_entry("PostToolUse", "post 3", "t3"),
        ]
        path = tmp_path / "t.jsonl"
        offset, seen, reads = 0, [], []
        # The file grows entry by entry; each read starts where the last one ended.
        for n in range(1, len(entries) + 1):
            _write_transcript(path, entries[:n])
            hooks, offset = read_new_tool_hooks(str(path), offset)
            reads.append(len(hooks))
            seen += hooks

        assert reads == [0, 1, 0, 0, 1, 1, 0, 1, 1]
        assert [(h["name"], h["tool_use_id"]) for h in seen] == [
            ("UserPromptSubmit", "hook-1"),
            ("PreToolUse", "t1"),
            ("PostToolUse", "t1"),
            ("PreToolUse", "t2"),
            ("PostToolUse", "t3"),
        ]
        assert offset == path.stat().st_size

        # A line the CLI is still writing waits for the next read.
        whole = json.dumps(_hook_entry("PreToolUse", "pre 4", "t4")) + "\n"
        with open(path, "a") as f:
            f.write(whole[:40])
        assert read_new_tool_hooks(str(path), offset) == ([], offset)
        with open(path, "a") as f:
            f.write(whole[40:])
        hooks, offset = read_new_tool_hooks(str(path), offset)
        assert [h["output"] for h in hooks] == ["pre 4"]

        # A file shorter than the offset is read from the start.
        _write_transcript(path, entries[:5])
        hooks, offset = read_new_tool_hooks(str(path), offset)
        assert [h["output"] for h in hooks] == ["prompt context", "pre 1"]
        assert offset == path.stat().st_size
        assert read_new_tool_hooks("/nonexistent/t.jsonl", 7) == ([], 7)

    def test_scan_from_a_saved_start_reads_the_same_hooks(self, tmp_path):
        from langsmith.integrations.claude_agent_sdk._usage import scan_hook_outputs

        entries = [_hook_entry("SessionStart", "before any prompt")]
        for i in range(4):
            entries += [
                {"type": "user", "promptId": f"p{i}", "message": {"content": f"prompt {i}"}},
                _hook_entry("UserPromptSubmit", f"prompt context {i}"),
                {"type": "assistant", "message": {"id": f"m{i}", "content": []}},
                _hook_entry("PreToolUse", f"pre {i}", f"tool_{i}"),
                {"type": "user", "promptId": f"p{i}", "message": {"content": [{"type": "tool_result"}]}},
                _hook_entry("PostToolUse", f"post {i}", f"tool_{i}"),
                # Saved after the last message: belongs to the next prompt.
                _hook_entry("SessionStart", f"resumed {i}"),
            ]
        path = tmp_path / "t.jsonl"
        start = None
        starts = []
        # The file grows entry by entry; each read starts where the last one said.
        for n in range(1, len(entries) + 1):
            _write_transcript(path, entries[:n])
            full, _ = scan_hook_outputs(str(path), last_prompt_only=True)
            resumed, start = scan_hook_outputs(str(path), last_prompt_only=True, start=start)
            assert resumed == full
            starts.append(start)

        assert starts[0] is None  # nothing to skip in the first prompt
        assert starts[-1][0] > starts[len(entries) // 2][0] > 0  # it moves forward with the prompts

        # A file rewritten with other content, same length: read from the top.
        rewritten = [
            _hook_entry("SessionStart", "top of the new file"),
            {"type": "user", "promptId": "p9", "message": {"content": "x" * 5000}},
            _hook_entry("UserPromptSubmit", "after a rewrite"),
        ]
        _write_transcript(path, rewritten)
        assert path.stat().st_size > starts[-1][0]
        assert [h["output"] for h in scan_hook_outputs(str(path), last_prompt_only=True, start=starts[-1])[0]] == [
            "top of the new file",
            "after a rewrite",
        ]

        # A file shorter than the saved start is read from the top.
        _write_transcript(path, entries[:3])
        assert scan_hook_outputs(str(path), last_prompt_only=True, start=starts[-1])[0] == [
            {"name": "SessionStart", "output": "before any prompt", "tool_use_id": "hook-1"},
            {"name": "UserPromptSubmit", "output": "prompt context 0", "tool_use_id": "hook-1"},
        ]


class TestMissingSubagentLLMRuns:
    """reconcile_from_transcripts creates LLM runs for subagent turns
    that were not seen in the live stream."""

    def test_creates_missing_llm_run_from_transcript(self, tmp_path):
        import json

        from langsmith.integrations.claude_agent_sdk._client import TurnLifecycle
        from langsmith.integrations.claude_agent_sdk._transcripts import (
            LLM_RUN_NAME,
            reconcile_from_transcripts,
        )

        # Create a subagent run
        parent = _make_parent_run()
        subagent_run = parent.create_child(
            name="foo",
            run_type="chain",
        )

        # Write a transcript with 2 turns
        transcript = tmp_path / "subagent.jsonl"
        lines = [
            {
                "type": "assistant",
                "message": {
                    "id": "msg_seen",
                    "model": "claude-haiku-4-5-20251001",
                    "content": [{"type": "tool_use", "id": "tu_1", "name": "Bash", "input": {}}],
                    "stop_reason": "tool_use",
                    "usage": {"input_tokens": 100, "output_tokens": 20},
                },
                "timestamp": "2025-01-01T00:00:01.000Z",
            },
            {
                "type": "assistant",
                "message": {
                    "id": "msg_missing",
                    "model": "claude-haiku-4-5-20251001",
                    "content": [{"type": "text", "text": "done"}],
                    "stop_reason": "end_turn",
                    "usage": {"input_tokens": 150, "output_tokens": 5},
                },
                "timestamp": "2025-01-01T00:00:03.000Z",
            },
        ]
        transcript.write_text("\n".join(json.dumps(entry) for entry in lines))

        # Set up tracker with msg_seen already created
        tracker = TurnLifecycle()
        existing_run = parent.create_child(
            name=LLM_RUN_NAME,
            run_type="llm",
        )
        tracker.llm_runs_by_message_id["msg_seen"] = existing_run

        # Register subagent transcript
        _hooks_module._default_session.subagent_transcript_paths.append((str(transcript), subagent_run))

        reconcile_from_transcripts(tracker)

        # msg_missing should now have an LLM run
        assert "msg_missing" in tracker.llm_runs_by_message_id
        new_run = tracker.llm_runs_by_message_id["msg_missing"]
        assert new_run.name == LLM_RUN_NAME
        assert new_run.run_type == "llm"
        assert new_run.parent_run_id == subagent_run.id
        assert new_run.outputs == {
            "content": [{"type": "text", "text": "done"}],
            "role": "assistant",
            "id": "msg_missing",
            "stop_reason": "end_turn",
        }

    def test_skips_already_seen_message_ids(self, tmp_path):
        import json

        from langsmith.integrations.claude_agent_sdk._client import TurnLifecycle
        from langsmith.integrations.claude_agent_sdk._transcripts import (
            LLM_RUN_NAME,
            reconcile_from_transcripts,
        )

        parent = _make_parent_run()
        subagent_run = parent.create_child(
            name="foo",
            run_type="chain",
        )

        transcript = tmp_path / "subagent.jsonl"
        lines = [
            {
                "type": "assistant",
                "message": {
                    "id": "msg_already_seen",
                    "model": "claude-haiku-4-5-20251001",
                    "content": [{"type": "text", "text": "hi"}],
                    "stop_reason": "end_turn",
                    "usage": {"input_tokens": 50, "output_tokens": 2},
                },
            },
        ]
        transcript.write_text("\n".join(json.dumps(entry) for entry in lines))

        tracker = TurnLifecycle()
        existing_run = parent.create_child(
            name=LLM_RUN_NAME,
            run_type="llm",
        )
        tracker.llm_runs_by_message_id["msg_already_seen"] = existing_run

        _hooks_module._default_session.subagent_transcript_paths.append((str(transcript), subagent_run))

        reconcile_from_transcripts(tracker)

        # Should still be the same run, not replaced
        assert tracker.llm_runs_by_message_id["msg_already_seen"] is existing_run


class TestSessionBinding:
    """Small unit guard for hooks bound to a client SessionState."""

    def test_bound_hook_uses_client_session(self):
        import asyncio
        import contextvars

        from langsmith.integrations.claude_agent_sdk._client import (
            _bind_hook_to_session,
        )
        from langsmith.integrations.claude_agent_sdk._hooks import (
            SessionState,
            _set_session_root,
            pre_tool_use_hook,
        )

        parent_run = _make_parent_run()
        session = SessionState()
        _set_session_root(session, parent_run)
        bound_hook = _bind_hook_to_session(pre_tool_use_hook, session)

        contextvars.Context().run(
            lambda: asyncio.run(
                bound_hook(
                    {"tool_name": "Bash", "tool_input": {"command": "echo hi"}},
                    "tool_bound_session",
                    MagicMock(),
                )
            )
        )

        assert "tool_bound_session" in session.active_tool_runs
        assert len(_hooks_module._default_session.active_tool_runs) == 0

    def test_bound_tool_handler_uses_client_session(self):
        from langsmith._internal import _context
        from langsmith.integrations.claude_agent_sdk._client import _wrap_tool_handler
        from langsmith.integrations.claude_agent_sdk._hooks import SessionState

        session = SessionState()
        tool_run = _make_parent_run().create_child(name="get_weather", run_type="tool")
        session.active_tool_runs["tool_1"] = (tool_run, 0.0)
        seen_parent = None

        async def handler(args):
            nonlocal seen_parent
            parent_ref = _context._PARENT_RUN_TREE_REF.get()
            seen_parent = parent_ref() if parent_ref else None
            return {"ok": args["ok"]}

        wrapped = _wrap_tool_handler(handler, session)
        result = asyncio.run(wrapped({"ok": True}))

        assert result == {"ok": True}
        assert seen_parent is tool_run

    def test_unbound_tool_handler_finds_registered_session_by_args(self):
        from langsmith._internal import _context
        from langsmith.integrations.claude_agent_sdk._client import _wrap_tool_handler
        from langsmith.integrations.claude_agent_sdk._hooks import (
            SessionState,
            _register_session,
            _unregister_session,
        )

        session = SessionState()
        tool_run = _make_parent_run().create_child(
            name="mcp__weather__get_weather",
            run_type="tool",
            inputs={"input": {"city": "SF"}},
        )
        session.active_tool_runs["tool_1"] = (tool_run, 0.0)
        token = _register_session(session)
        seen_parent = None

        async def handler(args):
            nonlocal seen_parent
            parent_ref = _context._PARENT_RUN_TREE_REF.get()
            seen_parent = parent_ref() if parent_ref else None
            return {"ok": True}

        try:
            wrapped = _wrap_tool_handler(handler, tool_name="get_weather")
            result = asyncio.run(wrapped({"city": "SF"}))
        finally:
            _unregister_session(session, token)

        assert result == {"ok": True}
        assert seen_parent is tool_run


class _FakeAssistantMessage:
    """Stand-in for ``claude_agent_sdk.AssistantMessage``.

    The run builder dispatches on ``type(msg).__name__``, so the class name
    matters as much as the attributes.
    """

    def __init__(
        self,
        content,
        message_id,
        stop_reason=None,
        model="claude-test",
        parent_tool_use_id=None,
    ):
        self.content = content
        self.message_id = message_id
        self.stop_reason = stop_reason
        self.model = model
        self.parent_tool_use_id = parent_tool_use_id


_FakeAssistantMessage.__name__ = "AssistantMessage"


def _write_transcript(path, entries):
    """Write entries as a Claude CLI JSONL transcript; return the path."""
    import json

    path.write_text("".join(json.dumps(e) + "\n" for e in entries))
    return str(path)


def _streamed_llm_run(parent, *, message_id, stop_reason):
    """Build an LLM run the way the live stream would, for reconcile tests."""
    from langsmith.integrations.claude_agent_sdk._client import (
        begin_llm_run_from_assistant_messages,
    )

    _, run = begin_llm_run_from_assistant_messages(
        [
            _FakeAssistantMessage(
                content=[{"type": "text", "text": "partial"}],
                message_id=message_id,
                stop_reason=stop_reason,
            )
        ],
        prompt="go",
        history=[],
        parent=parent,
    )
    return run


class TestStopReasonAndResponseId:
    """LSDK-522: `stop_reason` and the Anthropic message id reach run outputs.

    Values are provider-native and stored under the provider's own key names,
    matching `wrappers/_anthropic.py`. Mapping them onto the OTel semantic
    conventions is the exporter's job and is not covered here.
    """

    def test_live_message_with_stop_reason_is_stored(self):
        run = _streamed_llm_run(_make_parent_run(), message_id="msg_live", stop_reason="tool_use")

        assert run is not None
        assert run.outputs["stop_reason"] == "tool_use"
        assert run.outputs["id"] == "msg_live"
        assert run.outputs["role"] == "assistant"

    def test_absent_stop_reason_is_omitted_not_nulled(self):
        """The live stream relays ``stop_reason: null``; do not persist that."""
        run = _streamed_llm_run(_make_parent_run(), message_id="msg_live", stop_reason=None)

        assert run is not None
        assert "stop_reason" not in run.outputs
        assert run.outputs["id"] == "msg_live"

    def test_same_turn_merge_keeps_the_last_stop_reason(self):
        """A turn can arrive as several events; only the final one has it."""
        from langsmith.integrations.claude_agent_sdk import _tools
        from langsmith.integrations.claude_agent_sdk._client import TurnLifecycle

        _tools.set_parent_run_tree(_make_parent_run())
        try:
            tracker = TurnLifecycle()
            history: list = []
            for text, reason in (("thinking", None), ("done", "end_turn")):
                tracker.start_llm_run(
                    _FakeAssistantMessage(
                        content=[{"type": "text", "text": text}],
                        message_id="msg_split",
                        stop_reason=reason,
                    ),
                    prompt="go",
                    history=history,
                )
        finally:
            _tools.clear_parent_run_tree()

        run = tracker.llm_runs_by_message_id["msg_split"]
        assert run.outputs["stop_reason"] == "end_turn"
        assert run.outputs["id"] == "msg_split"

    def test_transcript_patches_a_streamed_run_that_had_no_stop_reason(self, tmp_path):
        """The production path: the stream has no reason, the transcript does.

        This is what the customer actually hits. A fix that only writes the
        live value would leave this run with no stop reason at all.
        """
        from langsmith.integrations.claude_agent_sdk._client import TurnLifecycle
        from langsmith.integrations.claude_agent_sdk._transcripts import (
            reconcile_from_transcripts,
        )

        tracker = TurnLifecycle()
        run = _streamed_llm_run(_make_parent_run(), message_id="msg_stream", stop_reason=None)
        tracker.llm_runs_by_message_id["msg_stream"] = run
        assert "stop_reason" not in run.outputs

        _hooks_module._default_session.main_transcript_path = _write_transcript(
            tmp_path / "main.jsonl",
            [
                {
                    "type": "assistant",
                    "message": {"id": "msg_stream", "stop_reason": None},
                },
                {
                    "type": "assistant",
                    "message": {"id": "msg_stream", "stop_reason": "tool_use"},
                },
            ],
        )

        reconcile_from_transcripts(tracker)

        assert run.outputs["stop_reason"] == "tool_use"
        assert run.outputs["id"] == "msg_stream"

    def test_result_message_fills_the_final_turn(self):
        """The last turn has no other source for its stop reason.

        Its assistant events carry ``stop_reason: null`` and the CLI has not
        yet flushed the matching transcript entry when reconcile runs, so
        without this the closing ``end_turn`` is lost on every conversation.
        """
        from langsmith.integrations.claude_agent_sdk._client import TurnLifecycle

        tracker = TurnLifecycle()
        tracker.last_main_run = _streamed_llm_run(_make_parent_run(), message_id="msg_final", stop_reason=None)

        tracker.set_stop_reason_from_result(MagicMock(stop_reason="end_turn"))

        assert tracker.last_main_run.outputs["stop_reason"] == "end_turn"

    def test_result_message_skips_a_trailing_subagent_turn(self):
        """A conversation can end while a subagent spoke last.

        Interrupt, max turns or a denied permission all leave a subagent
        turn as the most recent run. The ``ResultMessage`` stop reason
        describes the conversation, so it belongs to the main agent's final
        turn — not to whichever subagent happened to be talking.
        """
        from langsmith.integrations.claude_agent_sdk import _tools
        from langsmith.integrations.claude_agent_sdk._client import TurnLifecycle

        _tools.set_parent_run_tree(_make_parent_run())
        try:
            tracker = TurnLifecycle()
            history: list = []
            tracker.start_llm_run(
                _FakeAssistantMessage(
                    content=[{"type": "text", "text": "delegating"}],
                    message_id="msg_main",
                ),
                prompt="go",
                history=history,
            )
            tracker.start_llm_run(
                _FakeAssistantMessage(
                    content=[{"type": "text", "text": "subagent working"}],
                    message_id="msg_sub",
                    parent_tool_use_id="toolu_agent_1",
                ),
                prompt=None,
                history=history,
            )
        finally:
            _tools.clear_parent_run_tree()

        tracker.set_stop_reason_from_result(MagicMock(stop_reason="max_turns"))

        runs = tracker.llm_runs_by_message_id
        assert runs["msg_main"].outputs["stop_reason"] == "max_turns"
        assert "stop_reason" not in runs["msg_sub"].outputs

    def test_result_message_does_not_override_a_known_stop_reason(self):
        from langsmith.integrations.claude_agent_sdk._client import TurnLifecycle

        tracker = TurnLifecycle()
        tracker.last_main_run = _streamed_llm_run(_make_parent_run(), message_id="msg_final", stop_reason="tool_use")

        tracker.set_stop_reason_from_result(MagicMock(stop_reason="end_turn"))

        assert tracker.last_main_run.outputs["stop_reason"] == "tool_use"

    def test_transcript_wins_over_the_result_message_value(self, tmp_path):
        """Per-message transcript data beats the conversation-level value."""
        from langsmith.integrations.claude_agent_sdk._client import TurnLifecycle
        from langsmith.integrations.claude_agent_sdk._transcripts import (
            reconcile_from_transcripts,
        )

        tracker = TurnLifecycle()
        run = _streamed_llm_run(_make_parent_run(), message_id="msg_final", stop_reason=None)
        tracker.last_main_run = run
        tracker.llm_runs_by_message_id["msg_final"] = run
        tracker.set_stop_reason_from_result(MagicMock(stop_reason="end_turn"))
        assert run.outputs["stop_reason"] == "end_turn"

        _hooks_module._default_session.main_transcript_path = _write_transcript(
            tmp_path / "main.jsonl",
            [
                {
                    "type": "assistant",
                    "message": {"id": "msg_final", "stop_reason": "max_tokens"},
                },
            ],
        )

        reconcile_from_transcripts(tracker)

        assert run.outputs["stop_reason"] == "max_tokens"

    def test_undecodable_transcript_is_skipped(self, tmp_path):
        from langsmith.integrations.claude_agent_sdk._usage import (
            read_llm_turns_from_transcript,
            read_usage_and_stop_reasons_from_transcript,
        )

        path = tmp_path / "main.jsonl"
        path.write_bytes(b'{"type": "assistant", "message": {"id": "\xff"}}\n')
        assert read_usage_and_stop_reasons_from_transcript(str(path)) == ({}, {})
        assert read_llm_turns_from_transcript(str(path)) == []

    def test_reconcile_does_not_invent_an_unknown_stop_reason(self, tmp_path):
        from langsmith.integrations.claude_agent_sdk._client import TurnLifecycle
        from langsmith.integrations.claude_agent_sdk._transcripts import (
            reconcile_from_transcripts,
        )

        tracker = TurnLifecycle()
        run = _streamed_llm_run(_make_parent_run(), message_id="msg_stream", stop_reason=None)
        tracker.llm_runs_by_message_id["msg_stream"] = run

        _hooks_module._default_session.main_transcript_path = _write_transcript(
            tmp_path / "main.jsonl",
            [
                {
                    "type": "assistant",
                    "message": {"id": "msg_stream", "stop_reason": None},
                },
            ],
        )

        reconcile_from_transcripts(tracker)

        # The id is always knowable; the stop reason is never invented.
        assert run.outputs["id"] == "msg_stream"
        assert "stop_reason" not in run.outputs

    def test_transcript_patches_usage_alongside_stop_reason(self, tmp_path):
        """Usage and stop reason share one reconcile pass and one reader.

        Nothing else covers the usage half, so a regression there would be
        silent.
        """
        from langsmith.integrations.claude_agent_sdk._client import TurnLifecycle
        from langsmith.integrations.claude_agent_sdk._transcripts import (
            reconcile_from_transcripts,
        )

        tracker = TurnLifecycle()
        run = _streamed_llm_run(_make_parent_run(), message_id="m1", stop_reason=None)
        tracker.llm_runs_by_message_id["m1"] = run

        _hooks_module._default_session.main_transcript_path = _write_transcript(
            tmp_path / "main.jsonl",
            [
                # Partial chunk: low output_tokens, no stop reason yet.
                {
                    "type": "assistant",
                    "message": {
                        "id": "m1",
                        "stop_reason": None,
                        "usage": {"input_tokens": 11, "output_tokens": 1},
                    },
                },
                # Final chunk wins for both fields.
                {
                    "type": "assistant",
                    "message": {
                        "id": "m1",
                        "stop_reason": "end_turn",
                        "usage": {"input_tokens": 11, "output_tokens": 7},
                    },
                },
            ],
        )

        reconcile_from_transcripts(tracker)

        usage = run.extra["metadata"]["usage_metadata"]
        assert usage["input_tokens"] == 11
        assert usage["output_tokens"] == 7
        assert usage["total_tokens"] == 18
        assert run.outputs["stop_reason"] == "end_turn"

    def test_multi_turn_transcript_patches_each_turn(self, tmp_path):
        """Reuses read_llm_turns_from_transcript, which keys by message id."""
        from langsmith.integrations.claude_agent_sdk._client import TurnLifecycle
        from langsmith.integrations.claude_agent_sdk._transcripts import (
            reconcile_from_transcripts,
        )

        tracker = TurnLifecycle()
        parent = _make_parent_run()
        for mid in ("m1", "m2"):
            tracker.llm_runs_by_message_id[mid] = _streamed_llm_run(parent, message_id=mid, stop_reason=None)

        _hooks_module._default_session.main_transcript_path = _write_transcript(
            tmp_path / "main.jsonl",
            [
                {"type": "user", "message": {"content": "hi"}},
                {"type": "assistant", "message": {"id": "m1", "stop_reason": None}},
                {
                    "type": "assistant",
                    "message": {"id": "m1", "stop_reason": "tool_use"},
                },
                {
                    "type": "assistant",
                    "message": {"id": "m2", "stop_reason": "end_turn"},
                },
            ],
        )

        reconcile_from_transcripts(tracker)

        assert tracker.llm_runs_by_message_id["m1"].outputs["stop_reason"] == "tool_use"
        assert tracker.llm_runs_by_message_id["m2"].outputs["stop_reason"] == "end_turn"


# ── Fakes mirroring the SDK shapes _client.py dispatches on by class name ────


class TextBlock:
    def __init__(self, text):
        self.text = text


class AssistantMessage:
    def __init__(self, text, message_id):
        self.content = [TextBlock(text)]
        self.model = "claude-test"
        self.message_id = message_id
        self.parent_tool_use_id = None
        self.usage = None


class ResultMessage:
    session_id = "sess_1"
    num_turns = 1


class FakeSDKClient:
    """Minimal ClaudeSDKClient: receive_response() delegates to receive_messages()."""

    def __init__(self, options=None):
        self.options = options
        self._turns = 0

    async def query(self, prompt):
        pass

    async def receive_messages(self):
        # Never ends on its own, like the real stream: one turn per loop.
        while True:
            self._turns += 1
            yield AssistantMessage(f"hi {self._turns}", f"msg_{self._turns}")
            yield ResultMessage()

    async def receive_response(self):
        async for msg in self.receive_messages():
            yield msg
            if isinstance(msg, ResultMessage):
                return


class TestReceiveMessagesInstrumented:
    @pytest.fixture
    def root_runs(self, monkeypatch):
        from langsmith.integrations.claude_agent_sdk import _client as _client_module

        created = []
        real_trace = _client_module.trace

        class RecordingTrace(real_trace):
            def _setup(self):
                run = super()._setup()
                created.append(run)
                return run

        monkeypatch.setattr(_client_module, "trace", RecordingTrace)
        return created

    @pytest.fixture
    def client_cls(self):
        from langsmith.integrations.claude_agent_sdk._client import (
            instrument_claude_client,
        )

        cls = type("FakeSDKClient", (FakeSDKClient,), {})
        instrument_claude_client(cls)
        return cls

    def _run(self, coro):
        from langsmith import Client
        from langsmith.run_helpers import tracing_context

        mock_client = Client(session=MagicMock(), api_key="test", auto_batch_tracing=False)
        with tracing_context(enabled=True, client=mock_client):
            asyncio.run(coro)

    @pytest.mark.parametrize("configure_globally", [False, True])
    @pytest.mark.parametrize("enabled", [False, "local"])
    def test_disabled_tracing_does_not_send_spans(self, monkeypatch, configure_globally, enabled):
        import claude_agent_sdk
        from claude_agent_sdk import ClaudeAgentOptions, HookMatcher

        from langsmith.integrations.claude_agent_sdk import configure_claude_agent_sdk, trace_claude_agent_sdk_client
        from langsmith.run_helpers import tracing_context

        calls = []

        async def user_hook(*args):
            calls.append(args)
            return {}

        class Client(FakeSDKClient):
            _transport = None

            async def receive_messages(self):
                yield AssistantMessage("hi", "msg_1")
                for event in ("PreToolUse", "PostToolUse"):
                    for matcher in self.options.hooks[event]:
                        for hook in matcher.hooks:
                            await hook({"tool_name": "Read", "tool_input": {}, "tool_response": "hi"}, "t1", None)
                yield ResultMessage()

        monkeypatch.setattr(claude_agent_sdk, "ClaudeSDKClient", Client)
        monkeypatch.setattr(claude_agent_sdk, "SdkMcpTool", None)
        post, patch = MagicMock(), MagicMock()
        monkeypatch.setattr(RunTree, "post", post)
        monkeypatch.setattr(RunTree, "patch", patch)

        async def main():
            if configure_globally:
                assert configure_claude_agent_sdk()
            client = Client(ClaudeAgentOptions(hooks={"PreToolUse": [HookMatcher(hooks=[user_hook])]}))
            if not configure_globally:
                trace_claude_agent_sdk_client(client)
            with tracing_context(enabled=enabled, parent=RunTree(name="ambient", run_type="chain")):
                await client.query("prompt")
                messages = [message async for message in client.receive_response()]
            assert [type(message) for message in messages] == [AssistantMessage, ResultMessage]

        asyncio.run(main())
        assert len(calls) == 1
        post.assert_not_called()
        patch.assert_not_called()

    def test_per_client_tracing_requires_claude_agent_sdk(self, monkeypatch):
        from langsmith.integrations.claude_agent_sdk import trace_claude_agent_sdk_client

        monkeypatch.setitem(sys.modules, "claude_agent_sdk", None)
        with pytest.raises(ImportError, match=r"requires the Claude Agent SDK"):
            trace_claude_agent_sdk_client(FakeSDKClient())

    @pytest.mark.parametrize("configure_first", [False, True])
    def test_per_client_tracing(self, root_runs, monkeypatch, configure_first):
        import claude_agent_sdk
        from claude_agent_sdk import ClaudeAgentOptions, HookMatcher

        from langsmith.integrations.claude_agent_sdk import configure_claude_agent_sdk, trace_claude_agent_sdk_client
        from langsmith.run_helpers import get_tracing_context, tracing_context

        class Client(FakeSDKClient):
            _transport = None

            async def receive_messages(self):
                yield AssistantMessage("hi", "msg_1")
                await asyncio.sleep(0)
                for event in ("PreToolUse", "PostToolUse"):
                    for matcher in self.options.hooks.get(event, []):
                        for hook in matcher.hooks:
                            await hook({"tool_name": "Read", "tool_input": {"file_path": "test"}}, "same_id", None)
                yield ResultMessage()

        async def original_hook(*args):
            return {}

        monkeypatch.setattr(claude_agent_sdk, "ClaudeSDKClient", Client)
        monkeypatch.setattr(claude_agent_sdk, "SdkMcpTool", None)
        defaults = {"shared": "global", "global_only": True}
        shared_options = ClaudeAgentOptions(hooks={"PreToolUse": [HookMatcher(hooks=[original_hook])]})

        async def main():
            if configure_first:
                assert configure_claude_agent_sdk(name="global", metadata=defaults)
            a = trace_claude_agent_sdk_client(
                Client(shared_options), name="a", metadata={"shared": "a"}, thread_id="app-a"
            )
            b = Client(shared_options)
            assert trace_claude_agent_sdk_client(b, name="b", thread_id="app-b") is b
            assert trace_claude_agent_sdk_client(b, name="b", thread_id="app-b") is b

            async def run(client, receive):
                with tracing_context(
                    **{
                        **get_tracing_context(),
                        "metadata": {"session_id": "ambient", "conversation_id": "ambient", "shared": "ambient"},
                    }
                ):
                    await client.query("prompt")
                    stream = receive()
                    try:
                        async for message in stream:
                            if isinstance(message, ResultMessage):
                                break
                    finally:
                        await stream.aclose()
                    assert get_tracing_context()["metadata"]["session_id"] == "ambient"

            if not configure_first:
                plain = Client(shared_options)
                assert plain.options is shared_options
                await run(plain, plain.receive_messages)
                assert not root_runs
                plain._transport = object()
                assert configure_claude_agent_sdk(name="global", metadata=defaults)
                # Connected before configuration: traced, without adding hooks it can no longer read.
                await run(plain, plain.receive_messages)
                assert len(root_runs) == 1
                assert plain.options is shared_options

            await asyncio.gather(run(a, a.receive_messages), run(b, b.receive_response))
            default = Client(shared_options)
            with pytest.raises(ValueError, match="thread_id must not be empty"):
                trace_claude_agent_sdk_client(default, thread_id="")
            trace_claude_agent_sdk_client(default, thread_id=None)
            await run(default, default.receive_response)

        self._run(main())

        assert len(shared_options.hooks["PreToolUse"]) == 1
        assert len(root_runs) == (3 if configure_first else 4)
        by_name = {run.name: run for run in root_runs}
        for name in ("a", "b"):
            root = by_name[name]
            assert root.metadata["thread_id"] == root.metadata["session_id"] == f"app-{name}"
            assert root.metadata["claude_session_id"] == "sess_1"
            assert root.metadata["global_only"] is True
            assert root.metadata["shared"] == ("a" if name == "a" else "ambient")
            (tool,) = [child for child in root.child_runs if child.run_type == "tool"]
            assert tool.metadata["thread_id"] == f"app-{name}"
        default = by_name["global"]
        assert default.metadata["thread_id"] == default.metadata["session_id"] == "sess_1"
        assert "claude_session_id" not in default.metadata

    def test_receive_messages_creates_root_run(self, client_cls, root_runs):
        async def main():
            client = client_cls()
            await client.query("say hi")
            stream = client.receive_messages()
            async for msg in stream:
                if isinstance(msg, ResultMessage):
                    break
            # Completion must not depend on closing the suspended generator.
            assert root_runs[0].end_time is not None
            await stream.aclose()

        self._run(main())

        assert len(root_runs) == 1
        run = root_runs[0]
        assert run.name == "claude.conversation"
        assert run.error is None
        assert run.end_time is not None
        assert run.outputs["content"] == [{"type": "text", "text": "hi 1"}]
        assert [c.run_type for c in run.child_runs] == ["llm"]

    def test_stream_errors_propagate(self, root_runs):
        from langsmith.integrations.claude_agent_sdk._client import (
            instrument_claude_client,
        )

        class Failing(FakeSDKClient):
            async def receive_messages(self):
                yield AssistantMessage("hi", "msg_1")
                raise RuntimeError("transport died")

        instrument_claude_client(Failing)

        async def main():
            client = Failing()
            await client.query("say hi")
            async for _ in client.receive_messages():
                pass

        with pytest.raises(RuntimeError, match="transport died"):
            self._run(main())

        assert len(root_runs) == 1
        assert "transport died" in (root_runs[0].error or "")
        assert root_runs[0].end_time is not None

    def test_breaking_out_mid_stream_is_cancelled(self, client_cls, root_runs, monkeypatch):
        """Closing the stream before a ResultMessage cancels the run and its orphans."""
        from langsmith.integrations.claude_agent_sdk import _client as _client_module

        seen = {}
        real_clear = _client_module.clear_active_tool_runs

        def recording_clear(session):
            # Orphaned tool/subagent runs end cancelled iff this flag is set.
            seen["cancelled"] = session.cancelled
            return real_clear(session)

        monkeypatch.setattr(_client_module, "clear_active_tool_runs", recording_clear)

        async def main():
            client = client_cls()
            await client.query("say hi")
            stream = client.receive_messages()
            async for msg in stream:
                assert isinstance(msg, AssistantMessage)  # no ResultMessage yet
                break
            await stream.aclose()

        self._run(main())

        assert len(root_runs) == 1
        run = root_runs[0]
        assert run.status == "cancelled"
        assert run.error == "Cancelled"
        assert run.end_time is not None
        assert seen["cancelled"] is True

    def test_receive_response_not_double_traced(self, client_cls, root_runs):
        async def main():
            client = client_cls()
            await client.query("say hi")
            async for _ in client.receive_response():
                pass

        self._run(main())

        assert len(root_runs) == 1
        assert root_runs[0].error is None
        assert root_runs[0].end_time is not None

    @pytest.mark.parametrize("method", ["receive_messages", "receive_response"])
    def test_result_ends_run_before_yield(self, client_cls, root_runs, method):
        from langsmith.run_helpers import get_current_run_tree, trace

        async def main():
            client = client_cls()
            with trace("caller") as parent:
                for prompt in ("first", "second"):
                    await client.query(prompt)
                    stream = getattr(client, method)()
                    async for msg in stream:
                        assert get_current_run_tree() is parent
                        if isinstance(msg, ResultMessage):
                            run = root_runs[-1]
                            assert run.end_time is not None
                            assert run.error is None
                            assert run.parent_run_id == parent.id
                            assert run.inputs["prompt"] == prompt
                            assert abs(run.start_time.timestamp() - client._ls_start_time) < 0.001
                            assert all(c.end_time is not None for c in run.child_runs)
                            break
                    await stream.aclose()
                assert len(root_runs) == 2
                parent.end()

        self._run(main())

    def test_multiple_responses_in_one_stream(self, client_cls, root_runs):
        from langsmith.run_helpers import get_current_run_tree

        async def main():
            client = client_cls()
            await client.query("first")
            stream = client.receive_messages()
            async for msg in stream:
                assert get_current_run_tree() is None
                if isinstance(msg, ResultMessage):
                    assert root_runs[-1].end_time is not None
                    if len(root_runs) == 1:
                        await client.query("second")
                    else:
                        break
            await stream.aclose()

        self._run(main())
        assert len(root_runs) == 2
        for run, prompt in zip(root_runs, ["first", "second"]):
            assert run.parent_run_id is None
            assert run.inputs["prompt"] == prompt
            assert run.metadata["thread_id"] == "sess_1"
            assert len(run.child_runs) == 1
            assert run.child_runs[0].inputs["messages"][0]["content"] == prompt

    def test_early_close_restores_context(self, client_cls, root_runs):
        from langsmith.run_helpers import get_current_run_tree

        async def main():
            client = client_cls()
            await client.query("first")
            stream = client.receive_messages()
            await stream.__anext__()
            assert get_current_run_tree() is None
            await stream.aclose()
            assert root_runs[0].end_time is not None
            assert root_runs[0].status == "cancelled"
            assert get_current_run_tree() is None

        self._run(main())

    def test_receive_response_is_not_patched(self, client_cls):
        assert client_cls.receive_response is FakeSDKClient.receive_response

    @pytest.mark.parametrize("with_result", [False, True])
    def test_finite_stream_closes_without_extra_run(self, root_runs, with_result):
        from langsmith.integrations.claude_agent_sdk._client import (
            instrument_claude_client,
        )

        closed = []

        class Finite(FakeSDKClient):
            async def receive_messages(self):
                try:
                    yield AssistantMessage("hi", "msg_1")
                    if with_result:
                        yield ResultMessage()
                finally:
                    closed.append(True)

        instrument_claude_client(Finite)

        async def main():
            client = Finite()
            await client.query("hi")
            async for _ in client.receive_messages():
                pass

        self._run(main())
        assert closed == [True]
        assert len(root_runs) == 1
        assert root_runs[0].end_time is not None
        assert root_runs[0].error is None

    def test_tool_hooks_attach_to_each_response(self, root_runs):
        from langsmith.integrations.claude_agent_sdk._client import (
            instrument_claude_client,
        )

        class WithTools(FakeSDKClient):
            async def receive_messages(self):
                for i in range(2):
                    yield AssistantMessage("calling tool", f"msg_{i}")
                    await pre_tool_use_hook(
                        {"tool_name": "Bash", "tool_input": {"command": "echo hi"}},
                        f"tool_{i}",
                        MagicMock(),
                    )
                    await post_tool_use_hook(
                        {"tool_name": "Bash", "tool_response": "hi"},
                        f"tool_{i}",
                        MagicMock(),
                    )
                    yield ResultMessage()

        instrument_claude_client(WithTools)

        async def main():
            client = WithTools()
            await client.query("first")
            async for msg in client.receive_messages():
                if isinstance(msg, ResultMessage):
                    await client.query("second")

        self._run(main())
        assert len(root_runs) == 2
        for run in root_runs:
            tools = [child for child in run.child_runs if child.run_type == "tool"]
            assert len(tools) == 1
            assert tools[0].end_time is not None
            assert tools[0].error is None

    @pytest.mark.parametrize("capture", [True, False])
    def test_hook_outputs_attach_to_their_runs(self, root_runs, tmp_path, monkeypatch, capture):
        from langsmith import Client
        from langsmith.integrations.claude_agent_sdk._client import (
            instrument_claude_client,
        )

        set_tracing_config(capture_hook_outputs=capture)
        transcript = tmp_path / "main.jsonl"
        entries = []
        patches = []
        real_update_run = Client.update_run

        def recording_update_run(self, *args, **kwargs):
            patches.append(kwargs)
            return real_update_run(self, *args, **kwargs)

        monkeypatch.setattr(Client, "update_run", recording_update_run)

        class WithUserHooks(FakeSDKClient):
            async def receive_messages(self):
                for i in range(2):
                    # The CLI has saved this much by the time the response ends.
                    entries.extend(
                        [
                            {"type": "user", "message": {"content": f"prompt {i}"}},
                            _hook_entry("UserPromptSubmit", f"prompt context {i}"),
                            _hook_entry("PreToolUse", f"pre {i}", f"tool_{i}"),
                            _hook_entry("PostToolUse", f"post {i}", f"tool_{i}"),
                            _hook_entry("Stop", f"stop {i}"),
                        ]
                    )
                    _write_transcript(transcript, entries)
                    yield AssistantMessage("calling tool", f"msg_{i}")
                    await pre_tool_use_hook(
                        {
                            "tool_name": "Bash",
                            "tool_input": {"command": "echo hi"},
                            "transcript_path": str(transcript),
                        },
                        f"tool_{i}",
                        MagicMock(),
                    )
                    await post_tool_use_hook(
                        {"tool_name": "Bash", "tool_response": {"stdout": "hi"}},
                        f"tool_{i}",
                        MagicMock(),
                    )
                    yield ResultMessage()

        instrument_claude_client(WithUserHooks)

        async def main():
            client = WithUserHooks()
            await client.query("prompt 0")
            async for msg in client.receive_messages():
                if isinstance(msg, ResultMessage):
                    await client.query("prompt 1")

        self._run(main())

        assert len(root_runs) == 2
        for i, root in enumerate(root_runs):
            (tool,) = [child for child in root.child_runs if child.run_type == "tool"]
            tool_patches = [p for p in patches if p["run_id"] == tool.id]
            # One patch per tool run either way: a second one would not land.
            assert len(tool_patches) == 1
            assert tool_patches[0]["outputs"] == tool.outputs
            assert tool.end_time is not None
            (root_patch,) = [p for p in patches if p["run_id"] == root.id]

            if not capture:
                assert tool.inputs == {"input": {"command": "echo hi"}}
                assert tool.outputs == {"stdout": "hi"}
                assert "hooks" not in root.outputs
                assert "hooks" not in root.inputs
                # Unchanged: the root run is patched without its inputs.
                assert root_patch.get("inputs") is None
                continue

            # Each response only gets the hooks of its own prompt.
            assert root.inputs["hooks"] == [{"name": "UserPromptSubmit", "output": f"prompt context {i}"}]
            assert root.inputs["prompt"] == f"prompt {i}"
            assert root.outputs["hooks"] == [{"name": "Stop", "output": f"stop {i}"}]
            # The inputs changed after the run was posted, so the patch carries them.
            assert root_patch["inputs"] == root.inputs
            assert root.outputs["role"] == "assistant"
            assert tool.inputs == {
                "input": {"command": "echo hi"},
                "hooks": [{"name": "PreToolUse", "output": f"pre {i}"}],
            }
            assert tool.outputs == {
                "stdout": "hi",
                "hooks": [{"name": "PostToolUse", "output": f"post {i}"}],
            }
            # The inputs changed after the run was posted, so the patch carries them.
            assert tool_patches[0]["inputs"] == tool.inputs

    def test_tool_run_is_patched_with_its_hooks_when_the_next_turn_starts(self, root_runs, tmp_path, monkeypatch):
        from langsmith import Client
        from langsmith.integrations.claude_agent_sdk._client import (
            instrument_claude_client,
        )

        set_tracing_config(capture_hook_outputs=True)
        transcript = tmp_path / "main.jsonl"
        entries = [{"type": "user", "message": {"content": "prompt"}}]
        patches = []
        patched_at_turn = []
        real_update_run = Client.update_run

        def recording_update_run(self, *args, **kwargs):
            patches.append(kwargs)
            return real_update_run(self, *args, **kwargs)

        monkeypatch.setattr(Client, "update_run", recording_update_run)

        class TwoToolTurns(FakeSDKClient):
            async def receive_messages(self):
                for i in range(2):
                    yield AssistantMessage("calling tool", f"msg_{i}")
                    await pre_tool_use_hook(
                        {"tool_name": "Bash", "tool_input": {"command": "echo hi"}, "transcript_path": str(transcript)},
                        f"tool_{i}",
                        MagicMock(),
                    )
                    await post_tool_use_hook(
                        {"tool_name": "Bash", "tool_response": {"stdout": "hi"}}, f"tool_{i}", MagicMock()
                    )
                    entries.extend(
                        [
                            _hook_entry("PreToolUse", f"pre {i}", f"tool_{i}"),
                            _hook_entry("PostToolUse", f"post {i}", f"tool_{i}"),
                        ]
                    )
                    _write_transcript(transcript, entries)
                yield AssistantMessage("done", "msg_2")
                yield ResultMessage()

        instrument_claude_client(TwoToolTurns)

        async def main():
            client = TwoToolTurns()
            await client.query("prompt")
            async for _ in client.receive_messages():
                patched_at_turn.append(len({p["run_id"] for p in patches if "hooks" in (p.get("outputs") or {})}))

        self._run(main())

        # Messages: turn 0, turn 1, turn 2, result. A tool run is closed by
        # the turn that follows it, not by the end of the response.
        assert patched_at_turn[:3] == [0, 1, 2]
        (root,) = root_runs
        tools = [child for child in root.child_runs if child.run_type == "tool"]
        for i, tool in enumerate(tools):
            assert len([p for p in patches if p["run_id"] == tool.id]) == 1
            assert tool.inputs["hooks"] == [{"name": "PreToolUse", "output": f"pre {i}"}]
            assert tool.outputs["hooks"] == [{"name": "PostToolUse", "output": f"post {i}"}]
        # Hooks already on a tool run are not repeated on the root run.
        assert "hooks" not in root.outputs

    def test_tool_hook_saved_before_its_tool_ends_still_lands_on_the_tool_run(self, root_runs, tmp_path):
        from langsmith.integrations.claude_agent_sdk._client import (
            instrument_claude_client,
        )

        set_tracing_config(capture_hook_outputs=True)
        transcript = tmp_path / "main.jsonl"
        entries = [{"type": "user", "promptId": "p1", "message": {"content": "prompt"}}]
        reads = []

        class ToolStartsEarly(FakeSDKClient):
            async def tool(self, i, entries_before_post):
                await pre_tool_use_hook(
                    {"tool_name": "Bash", "tool_input": {"command": "echo hi"}, "transcript_path": str(transcript)},
                    f"tool_{i}",
                    MagicMock(),
                )
                entries.extend(entries_before_post)
                await post_tool_use_hook(
                    {"tool_name": "Bash", "tool_response": {"stdout": "hi"}}, f"tool_{i}", MagicMock()
                )
                entries.append(_hook_entry("PostToolUse", f"post {i}", f"tool_{i}"))
                _write_transcript(transcript, entries)

            async def receive_messages(self):
                yield AssistantMessage("calling tool", "msg_0")
                # The CLI already saved the next tool's PreToolUse hook: this
                # turn's read sees it one turn before that tool run is ready.
                await self.tool(
                    0, [_hook_entry("PreToolUse", "pre 0", "tool_0"), _hook_entry("PreToolUse", "pre 1", "tool_1")]
                )
                yield AssistantMessage("calling tool", "msg_1")
                await self.tool(1, [])
                yield AssistantMessage("calling tool", "msg_2")
                await self.tool(2, [_hook_entry("PreToolUse", "pre 2", "tool_2")])
                yield AssistantMessage("done", "msg_3")
                yield ResultMessage()

        instrument_claude_client(ToolStartsEarly)

        async def main():
            client = ToolStartsEarly()
            await client.query("prompt")
            async for _ in client.receive_messages():
                reads.append(client._ls_session.tool_hook_scan)

        self._run(main())

        (root,) = root_runs
        tools = [child for child in root.child_runs if child.run_type == "tool"]
        assert len(tools) == 3
        for i, tool in enumerate(tools):
            assert tool.inputs["hooks"] == [{"name": "PreToolUse", "output": f"pre {i}"}]
            assert tool.outputs["hooks"] == [{"name": "PostToolUse", "output": f"post {i}"}]
        assert "hooks" not in root.outputs
        # Each turn read on from where the previous one stopped.
        offsets = [scan[1] for scan in reads[1:4]]
        assert offsets == sorted(set(offsets)) and offsets[0] > 0

    def test_tool_hooks_saved_after_the_next_turn_starts_still_land_on_the_tool_run(
        self, root_runs, tmp_path, monkeypatch
    ):
        from langsmith import Client
        from langsmith.integrations.claude_agent_sdk._client import (
            instrument_claude_client,
        )

        set_tracing_config(capture_hook_outputs=True)
        transcript = tmp_path / "main.jsonl"
        entries = [{"type": "user", "promptId": "p1", "message": {"content": "prompt"}}]
        _write_transcript(transcript, entries)
        patches = []
        patched_at_turn = []
        real_update_run = Client.update_run

        def recording_update_run(self, *args, **kwargs):
            patches.append(kwargs)
            return real_update_run(self, *args, **kwargs)

        monkeypatch.setattr(Client, "update_run", recording_update_run)

        class SavesHooksLate(FakeSDKClient):
            async def receive_messages(self):
                for i in range(2):
                    yield AssistantMessage("calling tool", f"msg_{i}")
                    await pre_tool_use_hook(
                        {"tool_name": "Bash", "tool_input": {"command": "echo hi"}, "transcript_path": str(transcript)},
                        f"tool_{i}",
                        MagicMock(),
                    )
                    await post_tool_use_hook(
                        {"tool_name": "Bash", "tool_response": {"stdout": "hi"}}, f"tool_{i}", MagicMock()
                    )
                # Tool 0's hooks reach the file one turn late, tool 1's only
                # before the end: neither run is patched without its hooks.
                entries.extend(
                    [_hook_entry("PreToolUse", "pre 0", "tool_0"), _hook_entry("PostToolUse", "post 0", "tool_0")]
                )
                _write_transcript(transcript, entries)
                yield AssistantMessage("done", "msg_2")
                entries.extend(
                    [_hook_entry("PreToolUse", "pre 1", "tool_1"), _hook_entry("PostToolUse", "post 1", "tool_1")]
                )
                _write_transcript(transcript, entries)
                yield ResultMessage()

        instrument_claude_client(SavesHooksLate)

        async def main():
            client = SavesHooksLate()
            await client.query("prompt")
            async for _ in client.receive_messages():
                patched_at_turn.append(len({p["run_id"] for p in patches if "hooks" in (p.get("outputs") or {})}))

        self._run(main())

        # Messages: turn 0, turn 1, turn 2, result. Tool 0 waited one turn.
        assert patched_at_turn[:3] == [0, 0, 1]
        (root,) = root_runs
        tools = [child for child in root.child_runs if child.run_type == "tool"]
        for i, tool in enumerate(tools):
            assert len([p for p in patches if p["run_id"] == tool.id]) == 1
            assert tool.inputs["hooks"] == [{"name": "PreToolUse", "output": f"pre {i}"}]
            assert tool.outputs["hooks"] == [{"name": "PostToolUse", "output": f"post {i}"}]
        assert "hooks" not in root.inputs
        assert "hooks" not in root.outputs

    def test_prompt_queued_mid_response_keeps_tool_hooks_on_the_tool_run(self, root_runs, tmp_path):
        from langsmith.integrations.claude_agent_sdk._client import (
            instrument_claude_client,
        )

        set_tracing_config(capture_hook_outputs=True)
        transcript = tmp_path / "main.jsonl"
        entries = [{"type": "user", "promptId": "p1", "message": {"content": "prompt"}}]

        class QueuedWhileToolRuns(FakeSDKClient):
            async def receive_messages(self):
                entries.append({"type": "assistant", "message": {"id": "msg_0", "content": []}})
                yield AssistantMessage("calling tool", "msg_0")
                await pre_tool_use_hook(
                    {"tool_name": "Bash", "tool_input": {"command": "echo hi"}, "transcript_path": str(transcript)},
                    "tool_0",
                    MagicMock(),
                )
                await post_tool_use_hook(
                    {"tool_name": "Bash", "tool_response": {"stdout": "hi"}}, "tool_0", MagicMock()
                )
                entries.extend(
                    [
                        _hook_entry("PreToolUse", "pre", "tool_0"),
                        _hook_entry("PostToolUse", "post", "tool_0"),
                        # Saved by the CLI before the next turn starts.
                        {"type": "user", "promptId": "p2", "message": {"content": "queued"}},
                    ]
                )
                _write_transcript(transcript, entries)
                yield AssistantMessage("done", "msg_1")
                yield ResultMessage()

        instrument_claude_client(QueuedWhileToolRuns)

        async def main():
            client = QueuedWhileToolRuns()
            await client.query("prompt")
            async for _ in client.receive_messages():
                pass

        self._run(main())

        (root,) = root_runs
        (tool,) = [child for child in root.child_runs if child.run_type == "tool"]
        assert tool.inputs["hooks"] == [{"name": "PreToolUse", "output": "pre"}]
        assert tool.outputs["hooks"] == [{"name": "PostToolUse", "output": "post"}]
        assert "hooks" not in root.inputs
        assert "hooks" not in root.outputs

    def test_resumed_subagent_hooks_are_not_repeated_on_the_next_response(self, tmp_path):
        from types import SimpleNamespace

        from langsmith.integrations.claude_agent_sdk._hooks import SessionState
        from langsmith.integrations.claude_agent_sdk._transcripts import _attach_hook_outputs

        set_tracing_config(capture_hook_outputs=True)
        transcript = tmp_path / "agent.jsonl"
        session = SessionState()
        entries = []
        seen = []
        for i in range(2):
            # The resumed subagent appends to the same transcript.
            entries.append(_hook_entry("SubagentStop", f"stop {i}"))
            _write_transcript(transcript, entries)
            session.root_run = SimpleNamespace(inputs={}, outputs={})
            session.subagent_transcript_paths.append((str(transcript), MagicMock()))
            _attach_hook_outputs(session)
            seen.append(session.root_run.outputs.get("hooks"))
            session.subagent_transcript_paths.clear()  # as the end-of-response cleanup does

        assert seen == [[{"name": "SubagentStop", "output": "stop 0"}], [{"name": "SubagentStop", "output": "stop 1"}]]

    def test_subagent_message_inside_a_turn_does_not_release_its_tool_runs(self, root_runs, tmp_path):
        from langsmith.integrations.claude_agent_sdk._client import (
            instrument_claude_client,
        )

        set_tracing_config(capture_hook_outputs=True)
        transcript = tmp_path / "main.jsonl"
        entries = [{"type": "user", "message": {"content": "prompt"}}]
        _write_transcript(transcript, entries)

        class SubagentSpeaksMidTurn(FakeSDKClient):
            async def receive_messages(self):
                yield AssistantMessage("calling tools", "msg_0")
                await pre_tool_use_hook(
                    {"tool_name": "Bash", "tool_input": {"command": "echo hi"}, "transcript_path": str(transcript)},
                    "tool_0",
                    MagicMock(),
                )
                await post_tool_use_hook(
                    {"tool_name": "Bash", "tool_response": {"stdout": "hi"}}, "tool_0", MagicMock()
                )
                from_subagent = AssistantMessage("working", "sub_0")
                from_subagent.parent_tool_use_id = "agent_tool"
                yield from_subagent
                # Same main turn: the CLI has not saved the tool's hooks yet.
                yield AssistantMessage("one more block", "msg_0")
                entries.extend(
                    [_hook_entry("PreToolUse", "pre", "tool_0"), _hook_entry("PostToolUse", "post", "tool_0")]
                )
                _write_transcript(transcript, entries)
                yield AssistantMessage("done", "msg_1")
                yield ResultMessage()

        instrument_claude_client(SubagentSpeaksMidTurn)

        async def main():
            client = SubagentSpeaksMidTurn()
            await client.query("prompt")
            async for _ in client.receive_messages():
                pass

        self._run(main())

        (root,) = root_runs
        (tool,) = [child for child in root.child_runs if child.run_type == "tool"]
        assert tool.inputs["hooks"] == [{"name": "PreToolUse", "output": "pre"}]
        assert tool.outputs["hooks"] == [{"name": "PostToolUse", "output": "post"}]
        assert "hooks" not in root.inputs
        assert "hooks" not in root.outputs

    def test_prompt_hook_fired_before_the_previous_response_ended_keeps_its_hooks(self, root_runs, tmp_path):
        from langsmith.integrations.claude_agent_sdk._client import (
            instrument_claude_client,
        )
        from langsmith.integrations.claude_agent_sdk._hooks import user_prompt_submit_hook

        set_tracing_config(capture_hook_outputs=True)
        transcript = tmp_path / "main.jsonl"
        entries = []

        async def prompt_hook(i):
            entries.extend(
                [
                    {"type": "user", "message": {"content": f"prompt {i}"}},
                    _hook_entry("UserPromptSubmit", f"prompt context {i}"),
                ]
            )
            _write_transcript(transcript, entries)
            await user_prompt_submit_hook({"transcript_path": str(transcript)}, None, MagicMock())

        class QueuedPrompt(FakeSDKClient):
            async def receive_messages(self):
                await prompt_hook(0)
                entries.append({"type": "assistant", "message": {"id": "msg_0", "content": []}})
                yield AssistantMessage("answer 0", "msg_0")
                # The CLI moved on to the queued prompt; this response is
                # only cleaned up once its ResultMessage is read.
                await prompt_hook(1)
                yield ResultMessage()
                yield AssistantMessage("answer 1", "msg_1")
                yield ResultMessage()

        instrument_claude_client(QueuedPrompt)

        async def main():
            client = QueuedPrompt()
            await client.query("prompt 0")
            async for msg in client.receive_messages():
                if isinstance(msg, ResultMessage):
                    await client.query("prompt 1")

        self._run(main())

        assert len(root_runs) == 2
        # The first response does not take the hooks of the prompt saved after it.
        assert root_runs[0].inputs["hooks"] == [{"name": "UserPromptSubmit", "output": "prompt context 0"}]
        assert root_runs[1].inputs["hooks"] == [{"name": "UserPromptSubmit", "output": "prompt context 1"}]

    def test_held_tool_runs_are_patched_without_a_transcript(self, root_runs, monkeypatch):
        from langsmith import Client
        from langsmith.integrations.claude_agent_sdk._client import (
            instrument_claude_client,
        )

        set_tracing_config(capture_hook_outputs=True)
        patched = []
        real_update_run = Client.update_run

        def recording_update_run(self, *args, **kwargs):
            patched.append(kwargs["run_id"])
            return real_update_run(self, *args, **kwargs)

        monkeypatch.setattr(Client, "update_run", recording_update_run)

        class NoTranscript(FakeSDKClient):
            async def receive_messages(self):
                yield AssistantMessage("calling tool", "msg_1")
                await pre_tool_use_hook(
                    {
                        "tool_name": "Bash",
                        "tool_input": {"command": "echo hi"},
                        "transcript_path": "/nonexistent.jsonl",
                    },
                    "tool_1",
                    MagicMock(),
                )
                await post_tool_use_failure_hook({"tool_name": "Bash", "error": ERROR_MSG}, "tool_1", MagicMock())
                raise RuntimeError("transport died")

        instrument_claude_client(NoTranscript)

        async def main():
            client = NoTranscript()
            await client.query("hi")
            with pytest.raises(RuntimeError, match="transport died"):
                async for _ in client.receive_messages():
                    pass

        self._run(main())

        (tool,) = [child for child in root_runs[0].child_runs if child.run_type == "tool"]
        assert patched.count(tool.id) == 1
        assert tool.error == ERROR_MSG
        assert "hooks" not in tool.outputs

    def test_prompt_hook_records_the_transcript_path_before_capture_is_on(self, monkeypatch):
        from langsmith.integrations.claude_agent_sdk._client import (
            _inject_tracing_hooks,
        )

        fake_sdk = MagicMock()
        fake_sdk.HookMatcher = lambda matcher, hooks: MagicMock(hooks=hooks)
        monkeypatch.setitem(sys.modules, "claude_agent_sdk", fake_sdk)
        session = _hooks_module.SessionState()

        def inject(capture):
            set_tracing_config(capture_hook_outputs=capture)
            options = MagicMock()
            options.hooks = None
            _inject_tracing_hooks(options, session)
            return options.hooks

        # Hooks are set up while capture is off; capture is turned on afterwards.
        (matcher,) = inject(False)["UserPromptSubmit"]
        set_tracing_config(capture_hook_outputs=True)
        # A response with no tool call still finds its transcript.
        asyncio.run(matcher.hooks[0]({"transcript_path": "/tmp/t.jsonl"}, None, MagicMock()))
        assert session.main_transcript_path == "/tmp/t.jsonl"

    @pytest.mark.parametrize("ending", ["result", "exhaust", "error", "close"])
    def test_caller_can_change_context_between_messages(self, root_runs, ending):
        from langsmith.integrations.claude_agent_sdk._client import (
            instrument_claude_client,
        )
        from langsmith.run_helpers import (
            get_current_run_tree,
            get_tracing_context,
            trace,
            tracing_context,
        )

        class ChangingContext(FakeSDKClient):
            async def receive_messages(self):
                yield AssistantMessage("first", "msg_1")
                yield AssistantMessage("second", "msg_2")
                if ending == "result":
                    yield ResultMessage()
                elif ending == "error":
                    raise RuntimeError("transport died")

        instrument_claude_client(ChangingContext)

        async def main():
            client = ChangingContext()
            await client.query("hi")
            with trace("outer") as outer:
                stream = client.receive_messages()
                await stream.__anext__()
                assert get_current_run_tree() is outer
                with trace("inner") as inner:
                    with tracing_context(
                        tags=["inner-tag"],
                        metadata={"scope": "inner"},
                        client=MagicMock(),
                    ):
                        expected = get_tracing_context()
                        try:
                            await stream.__anext__()
                            assert get_tracing_context() == expected
                            if ending == "result":
                                assert isinstance(await stream.__anext__(), ResultMessage)
                            elif ending == "exhaust":
                                with pytest.raises(StopAsyncIteration):
                                    await stream.__anext__()
                            elif ending == "error":
                                with pytest.raises(RuntimeError, match="transport died"):
                                    await stream.__anext__()
                        finally:
                            await stream.aclose()
                        assert get_tracing_context() == expected
                    inner.end()
                assert get_current_run_tree() is outer
                outer.end()

        self._run(main())
        assert len(root_runs) == 1
        assert root_runs[0].end_time is not None
        assert len(root_runs[0].child_runs) == 2
        assert all(c.parent_run_id == root_runs[0].id for c in root_runs[0].child_runs)


class TestFinalTranscriptEntry:
    """The final reply's usage only comes from its transcript entry.

    The CLI writes that entry at about the moment it sends ``ResultMessage``,
    so the reconcile at the end of a response must wait for it (bounded).
    """

    _FINAL_ENTRY = {
        "type": "assistant",
        "message": {
            "id": "msg_final",
            "stop_reason": "end_turn",
            "usage": {"input_tokens": 12, "output_tokens": 5},
        },
    }

    def _tracker(self, message_id="msg_final"):
        from langsmith.integrations.claude_agent_sdk._client import TurnLifecycle

        tracker = TurnLifecycle()
        tracker.last_main_run = _streamed_llm_run(_make_parent_run(), message_id=message_id, stop_reason=None)
        return tracker

    def test_response_waits_for_a_late_final_entry(self, tmp_path, monkeypatch):
        import json

        from langsmith import Client
        from langsmith.integrations.claude_agent_sdk import _client as _client_module
        from langsmith.integrations.claude_agent_sdk._client import (
            instrument_claude_client,
        )
        from langsmith.run_helpers import tracing_context

        root_runs = []
        real_trace = _client_module.trace

        class RecordingTrace(real_trace):
            def _setup(self):
                run = super()._setup()
                root_runs.append(run)
                return run

        monkeypatch.setattr(_client_module, "trace", RecordingTrace)

        transcript = tmp_path / "main.jsonl"
        transcript.write_text("")
        final_entry = self._FINAL_ENTRY

        def write_final_entry():
            with open(transcript, "a") as f:
                f.write(json.dumps(final_entry) + "\n")

        class LateTranscript(FakeSDKClient):
            async def receive_messages(self):
                yield AssistantMessage("done", "msg_final")
                self._ls_session.main_transcript_path = str(transcript)
                # The CLI is still writing the entry when ResultMessage arrives.
                asyncio.get_running_loop().call_later(0.05, write_final_entry)
                yield ResultMessage()

        instrument_claude_client(LateTranscript)

        async def main():
            client = LateTranscript()
            await client.query("hi")
            stream = client.receive_messages()
            async for msg in stream:
                if isinstance(msg, ResultMessage):
                    break
            await stream.aclose()

        mock_client = Client(session=MagicMock(), api_key="test", auto_batch_tracing=False)
        with tracing_context(enabled=True, client=mock_client):
            asyncio.run(main())

        assert len(root_runs) == 1
        llm_runs = [c for c in root_runs[0].child_runs if c.run_type == "llm"]
        assert len(llm_runs) == 1
        usage = llm_runs[0].extra["metadata"].get("usage_metadata")
        assert usage is not None
        assert usage["input_tokens"] == 12
        assert usage["output_tokens"] == 5
        assert llm_runs[0].outputs["stop_reason"] == "end_turn"

    def test_returns_at_once_when_the_entry_is_on_disk(self, tmp_path):
        from langsmith.integrations.claude_agent_sdk._transcripts import (
            wait_for_final_transcript_entry,
        )

        session = _hooks_module.SessionState()
        session.main_transcript_path = _write_transcript(tmp_path / "main.jsonl", [self._FINAL_ENTRY])

        found = asyncio.run(wait_for_final_transcript_entry(self._tracker(), session, timeout=10))

        assert found is True

    def test_gives_up_after_the_timeout(self, tmp_path):
        import time

        from langsmith.integrations.claude_agent_sdk._transcripts import (
            wait_for_final_transcript_entry,
        )

        session = _hooks_module.SessionState()
        # Only a partial chunk: the entry with the stop reason never arrives.
        session.main_transcript_path = _write_transcript(
            tmp_path / "main.jsonl",
            [{"type": "assistant", "message": {"id": "msg_final", "stop_reason": None}}],
        )

        start = time.monotonic()
        found = asyncio.run(wait_for_final_transcript_entry(self._tracker(), session, timeout=0.1, poll_interval=0.01))

        assert found is False
        assert time.monotonic() - start < 2

    @pytest.mark.parametrize("case", ["no_path", "missing_file", "no_main_turn"])
    def test_does_not_wait_without_a_transcript_or_main_turn(self, tmp_path, case):
        from langsmith.integrations.claude_agent_sdk._client import TurnLifecycle
        from langsmith.integrations.claude_agent_sdk._transcripts import (
            wait_for_final_transcript_entry,
        )

        session = _hooks_module.SessionState()
        tracker = self._tracker()
        if case == "missing_file":
            session.main_transcript_path = str(tmp_path / "missing.jsonl")
        elif case == "no_main_turn":
            session.main_transcript_path = _write_transcript(tmp_path / "main.jsonl", [])
            tracker = TurnLifecycle()

        # A long timeout: these cases must return without polling at all.
        found = asyncio.run(wait_for_final_transcript_entry(tracker, session, timeout=30))

        assert found is False
