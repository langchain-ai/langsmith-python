"""Unit tests for OpenAIAgentsTracingProcessor metadata stamping."""

from types import SimpleNamespace
from unittest import mock

import pytest

pytest.importorskip("agents")

from agents import tracing  # noqa: E402

from langsmith import Client, tracing_context  # noqa: E402
from langsmith.integrations.openai_agents_sdk import (  # noqa: E402
    OpenAIAgentsTracingProcessor,
)


@pytest.fixture(autouse=True)
def isolated_tracing_context():
    with tracing_context(parent=False):
        yield


def _fake_trace(metadata=None, name="workflow", trace_id="trace-1"):
    return SimpleNamespace(
        name=name,
        trace_id=trace_id,
        metadata=metadata,
        export=lambda: {},
    )


def _run_trace_start(trace_metadata, processor_metadata=None, has_parent_runtree=True):
    """Fire on_trace_start and return the resulting run_extra.metadata."""
    client = mock.MagicMock(spec=Client)
    processor = OpenAIAgentsTracingProcessor(client=client, metadata=processor_metadata)
    trace = _fake_trace(metadata=trace_metadata)

    if has_parent_runtree:
        fake_parent = mock.MagicMock()
        fake_parent.create_child.return_value = mock.MagicMock()
        parent_return = fake_parent
    else:
        parent_return = None

    with mock.patch(
        "langsmith.integrations.openai_agents_sdk._openai_agents.get_current_run_tree",
        return_value=parent_return,
    ):
        processor.on_trace_start(trace)

    if has_parent_runtree:
        call = parent_return.create_child.call_args
        return call.kwargs["extra"]["metadata"]
    stored = next(iter(processor._runs.values()))
    return stored.extra["metadata"]


# ---------------------------------------------------------------------------
# on_trace_start
# ---------------------------------------------------------------------------


def test_stamps_default_root_when_no_parent_runtree():
    meta = _run_trace_start(trace_metadata=None, has_parent_runtree=False)
    assert meta["ls_agent_type"] == "root"


def test_no_default_stamp_when_nested_under_parent_runtree():
    meta = _run_trace_start(trace_metadata=None, has_parent_runtree=True)
    assert "ls_agent_type" not in meta


@pytest.mark.parametrize("user_tag", ["root", "middleware", "subagent", "compaction"])
def test_preserves_user_supplied_ls_agent_type(user_tag):
    meta = _run_trace_start(trace_metadata={"ls_agent_type": user_tag})
    assert meta["ls_agent_type"] == user_tag


def test_none_opt_out_at_trace_start_preserves_null():
    meta = _run_trace_start(trace_metadata={"ls_agent_type": None})
    assert meta["ls_agent_type"] is None


def test_trace_end_matches_trace_start_precedence():
    from unittest import mock as _mock

    from langsmith import Client
    from langsmith.integrations.openai_agents_sdk import (
        OpenAIAgentsTracingProcessor,
    )

    client = _mock.MagicMock(spec=Client)
    processor = OpenAIAgentsTracingProcessor(client=client, metadata={"ls_agent_type": "root"})
    run = _mock.MagicMock()
    run.extra = {"metadata": {}}
    processor._runs["trace-1"] = run
    processor._last_response_outputs["trace-1"] = {}

    trace = SimpleNamespace(
        trace_id="trace-1",
        name="Agent workflow",
        metadata={"ls_agent_type": "middleware"},
        export=lambda: {"metadata": {"ls_agent_type": "middleware"}},
    )
    processor.on_trace_end(trace)
    assert run.extra["metadata"]["ls_agent_type"] == "middleware"


def test_preserves_other_user_trace_metadata():
    meta = _run_trace_start(trace_metadata={"middleware_name": "entry_guardrail", "phase": "entry"})
    assert meta["middleware_name"] == "entry_guardrail"
    assert meta["phase"] == "entry"


def test_trace_metadata_wins_over_processor_metadata():
    meta = _run_trace_start(
        trace_metadata={"env": "prod"},
        processor_metadata={"env": "test"},
    )
    assert meta["env"] == "prod"


def test_redacted_response_span_keeps_usage_without_model_io():
    client = mock.MagicMock(spec=Client)
    processor = OpenAIAgentsTracingProcessor(client=client)
    trace = _fake_trace()
    span = SimpleNamespace(
        trace_id=trace.trace_id,
        span_id="response-1",
        parent_id=None,
        started_at=None,
        ended_at=None,
        error=None,
        span_data=tracing.ResponseSpanData(),
    )
    processor.on_trace_start(trace)
    processor.on_span_start(span)
    span.span_data.usage = {
        "input_tokens": 22,
        "input_tokens_details": {"cached_tokens": 12},
        "output_tokens": 8,
        "output_tokens_details": {"reasoning_tokens": 3},
        "total_tokens": 30,
    }
    processor.on_span_end(span)
    processor.on_trace_end(trace)

    (run,) = (call.kwargs for call in client.create_run.call_args_list if call.kwargs["run_type"] == "llm")
    assert not run["inputs"] and not run["outputs"]
    assert run["extra"]["metadata"]["usage_metadata"] == {
        "input_tokens": 22,
        "output_tokens": 8,
        "total_tokens": 30,
        "input_token_details": {"cache_read": 12},
        "output_token_details": {"reasoning": 3},
    }


# ---------------------------------------------------------------------------
# ls_agent_type detection (on_span_start)
# ---------------------------------------------------------------------------


def _make_run(run_type, parent_run=None):
    run = mock.MagicMock()
    run.run_type = run_type
    run.parent_run = parent_run
    return run


def _run_span_stamp(span_data, parent_run, existing_tag=None):
    """Fire on_span_start against a hand-built parent run and return the tag."""
    client = mock.MagicMock(spec=Client)
    processor = OpenAIAgentsTracingProcessor(client=client)

    parent_span_id = "parent-span"
    child_span_id = "child-span"
    processor._runs[parent_span_id] = parent_run

    child_run = mock.MagicMock()
    initial_meta = {"ls_agent_type": existing_tag} if existing_tag is not None else {}
    child_run.extra = {"metadata": initial_meta}
    parent_run.create_child.return_value = child_run

    child_span = SimpleNamespace(
        span_id=child_span_id,
        parent_id=parent_span_id,
        trace_id="trace-1",
        started_at=None,
        span_data=span_data,
    )

    processor.on_span_start(child_span)
    return child_run.extra["metadata"].get("ls_agent_type")


def _agent_span_data():
    span_data = mock.MagicMock(spec=tracing.AgentSpanData)
    span_data.export = mock.MagicMock(return_value={})
    span_data.name = "Some Agent"
    return span_data


def _guardrail_span_data():
    span_data = mock.MagicMock(spec=tracing.GuardrailSpanData)
    span_data.export = mock.MagicMock(return_value={})
    span_data.name = "entry_guardrail"
    return span_data


# ---- Subagent (agent run as a tool) ----


def test_subagent_stamps_when_agent_parent_is_tool():
    tool_run = _make_run("tool")
    assert _run_span_stamp(_agent_span_data(), tool_run) == "subagent"


def test_subagent_stamps_when_the_tool_is_further_above():
    # When an agent runs as a tool, an extra run sits between the tool and
    # the agent.
    tool_run = _make_run("tool")
    chain_run = _make_run("chain", parent_run=tool_run)
    assert _run_span_stamp(_agent_span_data(), chain_run) == "subagent"


def test_agent_with_no_tool_above_it_is_not_tagged():
    root_chain = _make_run("chain")
    assert _run_span_stamp(_agent_span_data(), root_chain) is None


def test_handoff_agent_inside_a_tool_is_tagged_subagent():
    # A handoff opens a new agent run beside the one it replaced, so an agent
    # handed off to inside a tool still has that tool above it.
    tool_run = _make_run("tool")
    chain_run = _make_run("chain", parent_run=tool_run)
    assert _run_span_stamp(_agent_span_data(), chain_run) == "subagent"


def test_subagent_overrides_inherited_root():
    tool_run = _make_run("tool")
    tag = _run_span_stamp(_agent_span_data(), tool_run, existing_tag="root")
    assert tag == "subagent"


@pytest.mark.parametrize("user_tag", ["middleware", "compaction", "subagent"])
def test_subagent_keeps_user_supplied_tag(user_tag):
    tool_run = _make_run("tool")
    assert _run_span_stamp(_agent_span_data(), tool_run, existing_tag=user_tag) == user_tag


# ---- Guardrail ----


def test_guardrail_stamps_middleware():
    root_chain = _make_run("chain")
    assert _run_span_stamp(_guardrail_span_data(), root_chain) == "middleware"


def test_guardrail_overrides_inherited_root():
    root_chain = _make_run("chain")
    assert _run_span_stamp(_guardrail_span_data(), root_chain, existing_tag="root") == "middleware"


@pytest.mark.parametrize("user_tag", ["middleware", "subagent", "compaction"])
def test_guardrail_keeps_user_supplied_tag(user_tag):
    root_chain = _make_run("chain")
    assert _run_span_stamp(_guardrail_span_data(), root_chain, existing_tag=user_tag) == user_tag


@pytest.mark.parametrize(
    ("service_tier", "input_details", "output_details"),
    [
        ("priority", {"priority": 60, "priority_cache_read": 40}, {"priority": 15, "priority_reasoning": 5}),
        ("fast", {"priority": 60, "priority_cache_read": 40}, {"priority": 15, "priority_reasoning": 5}),
        ("flex", {"flex": 60, "flex_cache_read": 40}, {"flex": 15, "flex_reasoning": 5}),
        (
            "ultrafast",
            {"ultrafast": 60, "ultrafast_cache_read": 40},
            {"ultrafast": 15, "ultrafast_reasoning": 5},
        ),
        ("default", {"cache_read": 40}, {"reasoning": 5}),
    ],
)
def test_response_span_usage_carries_service_tier(service_tier, input_details, output_details):
    from agents.tracing.span_data import ResponseSpanData
    from openai.types.responses import Response

    from langsmith.integrations.openai_agents_sdk._openai_agent_utils import (
        _extract_response_span_data,
    )

    response = Response.model_validate(
        {
            "id": "resp_1",
            "created_at": 0,
            "model": "gpt-6.1-sol",
            "object": "response",
            "output": [],
            "parallel_tool_calls": True,
            "tool_choice": "auto",
            "tools": [],
            "service_tier": service_tier,
            "usage": {
                "input_tokens": 100,
                "input_tokens_details": {"cached_tokens": 40, "cache_write_tokens": 0},
                "output_tokens": 20,
                "output_tokens_details": {"reasoning_tokens": 5},
                "total_tokens": 120,
            },
        }
    )

    data = _extract_response_span_data(ResponseSpanData(response=response, input="hi"))

    usage = data["metadata"]["usage_metadata"]
    assert usage["input_token_details"] == input_details
    assert usage["output_token_details"] == output_details
