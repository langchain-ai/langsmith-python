"""Unit tests for Anthropic wrapper processing functions."""

import json
import warnings
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from langsmith._internal._orjson import loads as _loads
from langsmith.anonymizer import SECRET_PLACEHOLDER
from langsmith.wrappers._anthropic import (
    _create_usage_metadata,
    _infer_ls_params,
    _message_to_outputs,
    _reduce_chat_chunks,
    _strip_not_given,
)


class TestCreateUsageMetadata:
    """Test _create_usage_metadata function."""

    def test_no_cache(self):
        result = _create_usage_metadata({"input_tokens": 100, "output_tokens": 50})
        assert result["input_tokens"] == 100
        assert result["output_tokens"] == 50
        assert result["total_tokens"] == 150
        assert "input_token_details" not in result

    def test_legacy_cache_tokens(self):
        # Anthropic reports cache tokens additively (not as subsets of input_tokens).
        # input_tokens=19 is the NON-cached portion; cache tokens are on top.
        result = _create_usage_metadata(
            {
                "input_tokens": 19,
                "output_tokens": 100,
                "cache_read_input_tokens": 32000,
                "cache_creation_input_tokens": 7000,
            }
        )
        assert result["input_tokens"] == 39019  # 19 + 32000 + 7000
        assert result["output_tokens"] == 100
        assert result["total_tokens"] == 39119  # 39019 + 100
        assert result["input_token_details"]["cache_read"] == 32000
        assert result["input_token_details"]["cache_creation"] == 7000

    def test_new_format_cache_object(self):
        result = _create_usage_metadata(
            {
                "input_tokens": 100,
                "output_tokens": 50,
                "cache_read_input_tokens": 500,
                "cache_creation": {
                    "ephemeral_5m_input_tokens": 800,
                    "ephemeral_1h_input_tokens": 200,
                },
            }
        )
        assert result["input_tokens"] == 1600  # 100 + 500 + 800 + 200
        assert result["output_tokens"] == 50
        assert result["total_tokens"] == 1650  # 1600 + 50
        assert result["input_token_details"]["cache_read"] == 500
        assert result["input_token_details"]["ephemeral_5m_input_tokens"] == 800
        assert result["input_token_details"]["ephemeral_1h_input_tokens"] == 200

    def test_only_cache_read(self):
        result = _create_usage_metadata(
            {
                "input_tokens": 50,
                "output_tokens": 30,
                "cache_read_input_tokens": 1000,
            }
        )
        assert result["input_tokens"] == 1050  # 50 + 1000
        assert result["output_tokens"] == 30
        assert result["total_tokens"] == 1080  # 1050 + 30
        assert result["input_token_details"]["cache_read"] == 1000

    def test_zero_cache_tokens_not_in_details(self):
        # Zero-valued cache fields should not appear in input_token_details
        result = _create_usage_metadata(
            {
                "input_tokens": 100,
                "output_tokens": 50,
                "cache_read_input_tokens": 0,
                "cache_creation_input_tokens": 0,
            }
        )
        assert result["input_tokens"] == 100
        assert result["total_tokens"] == 150
        assert "input_token_details" not in result

    def test_empty_usage(self):
        result = _create_usage_metadata({})
        assert result["input_tokens"] == 0
        assert result["output_tokens"] == 0
        assert result["total_tokens"] == 0


class TestMessageToOutputsToolCalls:
    """Test that _message_to_outputs converts Anthropic tool_use blocks
    to the OpenAI-compatible tool_calls format the LangSmith UI expects."""

    @staticmethod
    def _make_message(content, usage=None, stop_reason="end_turn"):
        msg = MagicMock()
        msg.model_dump.return_value = {
            "id": "msg_123",
            "role": "assistant",
            "content": content,
            "model": "claude-sonnet-4-20250514",
            "stop_reason": stop_reason,
            "type": "message",
            "usage": usage or {"input_tokens": 10, "output_tokens": 5},
        }
        return msg

    def test_tool_use_converted_to_tool_calls(self):
        msg = self._make_message(
            [
                {
                    "type": "tool_use",
                    "id": "toolu_abc",
                    "name": "get_weather",
                    "input": {"location": "SF", "unit": "celsius"},
                },
            ],
            stop_reason="tool_use",
        )
        result = _message_to_outputs(msg)

        assert result["content"] is None
        assert len(result["tool_calls"]) == 1
        tc = result["tool_calls"][0]
        assert tc["id"] == "toolu_abc"
        assert tc["type"] == "function"
        assert tc["index"] == 0
        assert tc["function"]["name"] == "get_weather"
        assert _loads(tc["function"]["arguments"]) == {
            "location": "SF",
            "unit": "celsius",
        }

    def test_text_only_has_no_tool_calls(self):
        msg = self._make_message([{"type": "text", "text": "Hello!"}])
        result = _message_to_outputs(msg)

        assert "tool_calls" not in result
        assert result["content"] == [{"type": "text", "text": "Hello!"}]

    def test_text_stripped_from_content_when_tool_calls_present(self):
        msg = self._make_message(
            [
                {"type": "text", "text": "Let me check."},
                {
                    "type": "tool_use",
                    "id": "toolu_1",
                    "name": "search",
                    "input": {"q": "weather"},
                },
            ],
            stop_reason="tool_use",
        )
        result = _message_to_outputs(msg)

        assert result["content"] == "Let me check."
        assert len(result["tool_calls"]) == 1

    def test_multiple_tool_calls_indexed(self):
        msg = self._make_message(
            [
                {
                    "type": "tool_use",
                    "id": "toolu_1",
                    "name": "get_weather",
                    "input": {"location": "SF"},
                },
                {
                    "type": "tool_use",
                    "id": "toolu_2",
                    "name": "get_stock",
                    "input": {"ticker": "AAPL"},
                },
            ],
            stop_reason="tool_use",
        )
        result = _message_to_outputs(msg)

        assert len(result["tool_calls"]) == 2
        assert result["tool_calls"][0]["index"] == 0
        assert result["tool_calls"][1]["index"] == 1
        assert result["tool_calls"][0]["function"]["name"] == "get_weather"
        assert result["tool_calls"][1]["function"]["name"] == "get_stock"


class TestMessageToOutputsParsedMessage:
    """Test that _message_to_outputs suppresses Pydantic warnings for parsed
    messages."""

    def test_no_pydantic_warning_for_parsed_beta_message(self):
        """ParsedBetaMessage triggers PydanticSerializationUnexpectedValue when
        model_dump() is called directly. Verify no warnings leak out."""
        msg = MagicMock()
        # Simulate ParsedBetaMessage: has parsed_output and emits warning on model_dump
        msg.parsed_output = MagicMock()

        def _model_dump_with_warning():
            warnings.warn(
                "PydanticSerializationUnexpectedValue",
                UserWarning,
                stacklevel=2,
            )
            return {
                "id": "msg_beta_123",
                "role": "assistant",
                "content": [{"type": "text", "text": "Hello"}],
                "model": "claude-sonnet-4-20250514",
                "stop_reason": "end_turn",
                "type": "message",
                "usage": {"input_tokens": 10, "output_tokens": 5},
            }

        msg.model_dump.side_effect = _model_dump_with_warning

        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            result = _message_to_outputs(msg)

        assert len(caught) == 0, f"Expected no warnings, got: {[str(w.message) for w in caught]}"
        assert result["content"] == [{"type": "text", "text": "Hello"}]

    def test_regular_message_warnings_not_suppressed(self):
        """For regular (non-parsed) messages, warnings from model_dump are not
        suppressed."""
        msg = MagicMock()
        del msg.parsed_output  # ensure attribute does not exist

        def _model_dump_with_warning():
            warnings.warn("some other warning", UserWarning, stacklevel=2)
            return {
                "id": "msg_123",
                "role": "assistant",
                "content": "Hello",
                "model": "claude-sonnet-4-20250514",
                "stop_reason": "end_turn",
                "type": "message",
                "usage": {"input_tokens": 10, "output_tokens": 5},
            }

        msg.model_dump.side_effect = _model_dump_with_warning

        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            _message_to_outputs(msg)

        assert len(caught) == 1
        assert "some other warning" in str(caught[0].message)


FAKE_TOKEN = "fake-token-for-tests-only"


def _mcp_servers(token: str = FAKE_TOKEN) -> list:
    return [
        {
            "type": "url",
            "url": "https://mcp.example.com/sse",
            "name": "example",
            "authorization_token": token,
        }
    ]


class TestRedactMCPServers:
    """`mcp_servers` may carry a bearer credential that must not be traced."""

    def test_strip_not_given_masks_authorization_token(self) -> None:
        server = _strip_not_given({"model": "m", "mcp_servers": _mcp_servers()})["mcp_servers"][0]

        assert server["authorization_token"] == SECRET_PLACEHOLDER
        assert server["type"] == "url"
        assert server["url"] == "https://mcp.example.com/sse"
        assert server["name"] == "example"

    def test_infer_ls_params_never_carries_the_token(self) -> None:
        """Guards against building invocation params from the raw kwargs."""
        params = _infer_ls_params({}, {"model": "m", "mcp_servers": _mcp_servers()})

        assert FAKE_TOKEN not in str(params)

    def test_does_not_mutate_the_callers_servers(self) -> None:
        """The same objects are sent to Anthropic, so they keep the real token."""
        servers = _mcp_servers()
        kwargs = {"model": "m", "mcp_servers": servers}

        _strip_not_given(kwargs)
        _infer_ls_params({}, kwargs)

        assert servers[0]["authorization_token"] == FAKE_TOKEN

    def test_masks_fields_that_are_not_explicitly_allowed(self) -> None:
        """A credential field added to the API later is masked by default."""
        server = _strip_not_given(
            {"mcp_servers": [{"name": "x", "type": "url", "url": "u", "future_secret": "s3cret"}]}
        )["mcp_servers"][0]

        assert server["future_secret"] == SECRET_PLACEHOLDER
        assert server["name"] == "x"

    def test_leaves_allowed_fields_untouched(self) -> None:
        servers = [{"name": "x", "type": "url", "url": "u"}]

        assert _strip_not_given({"mcp_servers": servers})["mcp_servers"] == servers

    @pytest.mark.parametrize(
        ("servers", "expected"),
        [
            ("not-a-list", "not-a-list"),
            ([None], [None]),
            ([["nested"]], [["nested"]]),
            ([], []),
            ((), []),  # tuples are normalized to lists
        ],
    )
    def test_tolerates_unexpected_shapes(self, servers, expected) -> None:
        assert _strip_not_given({"mcp_servers": servers})["mcp_servers"] == expected

    def test_none_is_dropped_by_strip_not_given(self) -> None:
        assert "mcp_servers" not in _strip_not_given({"mcp_servers": None})


class TestWrapAnthropicCompletions:
    """wrap_anthropic must tolerate clients without the legacy completions resource."""

    @staticmethod
    def _messages() -> SimpleNamespace:
        def create(*args, **kwargs):
            return None

        def stream(*args, **kwargs):
            return None

        return SimpleNamespace(create=create, stream=stream)

    def test_client_without_completions(self):
        from langsmith.wrappers import wrap_anthropic

        messages = self._messages()
        original_create = messages.create
        client = SimpleNamespace(messages=messages)

        wrapped = wrap_anthropic(client)  # type: ignore[type-var]

        assert wrapped is client
        assert not hasattr(client, "completions")
        assert client.messages.create is not original_create

    def test_client_with_completions_is_still_wrapped(self):
        from langsmith.wrappers import wrap_anthropic

        def completions_create(*args, **kwargs):
            return None

        client = SimpleNamespace(
            messages=self._messages(),
            completions=SimpleNamespace(create=completions_create),
        )

        wrap_anthropic(client)  # type: ignore[type-var]

        assert client.completions.create is not completions_create


@pytest.fixture
def text_stream_transport():
    import httpx

    events = [
        {
            "type": "message_start",
            "message": {
                "id": "msg_1",
                "type": "message",
                "role": "assistant",
                "model": "test",
                "content": [],
                "usage": {"input_tokens": 1, "output_tokens": 0},
            },
        },
        {"type": "content_block_start", "index": 0, "content_block": {"type": "text", "text": ""}},
        {"type": "content_block_delta", "index": 0, "delta": {"type": "text_delta", "text": "Hello"}},
        {"type": "content_block_stop", "index": 0},
        {
            "type": "message_delta",
            "delta": {"stop_reason": "end_turn", "stop_sequence": None},
            "usage": {"output_tokens": 2},
        },
        {"type": "message_stop"},
    ]
    body = "".join(f"event: {event['type']}\ndata: {json.dumps(event)}\n\n" for event in events)
    return httpx.MockTransport(lambda _: httpx.Response(200, text=body, headers={"Content-Type": "text/event-stream"}))


@pytest.fixture(params=[False, "local"], ids=["tracing-off", "tracing-on"])
def text_stream_trace(request):
    pytest.importorskip("anthropic")
    from langsmith import Client, tracing_context
    from langsmith.run_trees import RunTree

    parent = RunTree(name="parent", client=MagicMock(spec=Client)) if request.param else None
    with tracing_context(enabled=request.param, parent=parent or False):
        yield
    if parent is not None:
        (run,) = parent.child_runs
        assert run.outputs is not None
        assert run.outputs["content"][0]["text"] == "Hello"
        assert run.metadata["usage_metadata"]["total_tokens"] == 3


def test_text_stream(text_stream_transport, text_stream_trace):
    import anthropic

    from langsmith.wrappers import wrap_anthropic

    http_client = anthropic.DefaultHttpxClient(transport=text_stream_transport)
    with anthropic.Anthropic(base_url="https://example.test", api_key="test", http_client=http_client) as client:
        with wrap_anthropic(client).messages.stream(
            model="test", messages=[{"role": "user", "content": "Hi"}], max_tokens=8
        ) as stream:
            assert list(stream.text_stream) == ["Hello"]


async def test_async_text_stream(text_stream_transport, text_stream_trace):
    import anthropic

    from langsmith.wrappers import wrap_anthropic

    http_client = anthropic.DefaultAsyncHttpxClient(transport=text_stream_transport)
    async with anthropic.AsyncAnthropic(
        base_url="https://example.test", api_key="test", http_client=http_client
    ) as client:
        async with wrap_anthropic(client).messages.stream(
            model="test", messages=[{"role": "user", "content": "Hi"}], max_tokens=8
        ) as stream:
            assert [text async for text in stream.text_stream] == ["Hello"]


class TestReduceChatChunks:
    """_reduce_chat_chunks must work across Anthropic SDK accumulate_event signatures."""

    @staticmethod
    def _make_message() -> MagicMock:
        msg = MagicMock()
        del msg.parsed_output
        msg.model_dump.return_value = {
            "id": "msg_stream_1",
            "role": "assistant",
            "content": [{"type": "text", "text": "Hello"}],
            "model": "claude-sonnet-4-5",
            "stop_reason": "end_turn",
            "type": "message",
            "usage": {
                "input_tokens": 41,
                "cache_read_input_tokens": 1900,
                "cache_creation_input_tokens": 13,
                "output_tokens": 123,
            },
        }
        return msg

    def test_passes_shared_json_bufs_when_required(self, monkeypatch):
        """Anthropic >= 1.5 requires keyword-only json_bufs on accumulate_event."""
        seen_bufs: list[dict] = []
        final_msg = self._make_message()

        def fake_accumulate(*, event, current_snapshot, json_bufs):
            seen_bufs.append(json_bufs)
            json_bufs[event] = b"{}"
            return final_msg

        monkeypatch.setattr(
            "langsmith.wrappers._anthropic._get_sdk_accumulate_event",
            lambda: fake_accumulate,
        )

        result = _reduce_chat_chunks([0, 1])

        assert len(seen_bufs) == 2
        assert seen_bufs[0] is seen_bufs[1]
        assert seen_bufs[0] == {0: b"{}", 1: b"{}"}
        assert result["usage_metadata"]["input_tokens"] == 1954
        assert result["usage_metadata"]["output_tokens"] == 123
        assert result["usage_metadata"]["input_token_details"] == {
            "cache_read": 1900,
            "cache_creation": 13,
        }

    def test_omits_json_bufs_for_older_sdk_signature(self, monkeypatch):
        """Older Anthropic SDKs do not accept json_bufs."""
        final_msg = self._make_message()

        def legacy_accumulate(*, event, current_snapshot):
            return final_msg

        monkeypatch.setattr(
            "langsmith.wrappers._anthropic._get_sdk_accumulate_event",
            lambda: legacy_accumulate,
        )

        result = _reduce_chat_chunks(["chunk"])

        assert result["usage_metadata"]["input_tokens"] == 1954
        assert result["usage_metadata"]["output_tokens"] == 123

    def test_falls_back_cleanly_on_type_error(self, monkeypatch):
        """Unexpected accumulate_event signature drift should not crash the caller."""

        def broken_accumulate(*, event, current_snapshot, unexpected_required_arg):
            return None

        monkeypatch.setattr(
            "langsmith.wrappers._anthropic._get_sdk_accumulate_event",
            lambda: broken_accumulate,
        )

        chunks = ["chunk_a", "chunk_b"]
        assert _reduce_chat_chunks(chunks) == {"output": chunks}

    def test_with_real_anthropic_accumulate_event(self):
        """End-to-end check against the installed anthropic SDK's accumulate_event."""
        anthropic = pytest.importorskip("anthropic")
        from anthropic.types import (
            Message,
            RawContentBlockDeltaEvent,
            RawContentBlockStartEvent,
            RawContentBlockStopEvent,
            RawMessageDeltaEvent,
            RawMessageStartEvent,
            RawMessageStopEvent,
            TextBlock,
            TextDelta,
            Usage,
        )
        from anthropic.types.raw_message_delta_event import Delta

        events = [
            RawMessageStartEvent(
                type="message_start",
                message=Message(
                    id="msg_real_1",
                    type="message",
                    role="assistant",
                    content=[],
                    model="claude-sonnet-4-5",
                    stop_reason=None,
                    stop_sequence=None,
                    usage=Usage(
                        input_tokens=41,
                        cache_read_input_tokens=1900,
                        cache_creation_input_tokens=13,
                        output_tokens=1,
                    ),
                ),
            ),
            RawContentBlockStartEvent(
                type="content_block_start",
                index=0,
                content_block=TextBlock(type="text", text=""),
            ),
            RawContentBlockDeltaEvent(
                type="content_block_delta",
                index=0,
                delta=TextDelta(type="text_delta", text="Hello"),
            ),
            RawContentBlockStopEvent(type="content_block_stop", index=0),
            RawMessageDeltaEvent(
                type="message_delta",
                delta=Delta(stop_reason="end_turn", stop_sequence=None),
                usage=anthropic.types.MessageDeltaUsage(output_tokens=123),
            ),
            RawMessageStopEvent(type="message_stop"),
        ]

        result = _reduce_chat_chunks(events)

        assert result["id"] == "msg_real_1"
        assert result["content"][0]["text"] == "Hello"
        assert result["usage_metadata"]["input_tokens"] == 1954
        assert result["usage_metadata"]["output_tokens"] == 123
        assert result["usage_metadata"]["input_token_details"] == {
            "cache_read": 1900,
            "cache_creation": 13,
        }

    def test_with_real_anthropic_accumulate_event_tool_use(self):
        """Tool input JSON split across deltas must be reassembled through json_bufs."""
        pytest.importorskip("anthropic")
        from anthropic.types import RawMessageStreamEvent
        from pydantic import TypeAdapter

        raw_events = [
            {
                "type": "message_start",
                "message": {
                    "id": "msg_real_tool",
                    "type": "message",
                    "role": "assistant",
                    "content": [],
                    "model": "claude-sonnet-4-5",
                    "stop_reason": None,
                    "stop_sequence": None,
                    "usage": {"input_tokens": 10, "output_tokens": 1},
                },
            },
            {
                "type": "content_block_start",
                "index": 0,
                "content_block": {"type": "tool_use", "id": "toolu_1", "name": "get_weather", "input": {}},
            },
            {
                "type": "content_block_delta",
                "index": 0,
                "delta": {"type": "input_json_delta", "partial_json": '{"city": "Par'},
            },
            {
                "type": "content_block_delta",
                "index": 0,
                "delta": {"type": "input_json_delta", "partial_json": 'is"}'},
            },
            {"type": "content_block_stop", "index": 0},
            {
                "type": "message_delta",
                "delta": {"stop_reason": "tool_use", "stop_sequence": None},
                "usage": {"output_tokens": 20},
            },
            {"type": "message_stop"},
        ]
        adapter = TypeAdapter(RawMessageStreamEvent)
        events = [adapter.validate_python(event) for event in raw_events]

        result = _reduce_chat_chunks(events)

        assert result["tool_calls"][0]["function"]["name"] == "get_weather"
        assert json.loads(result["tool_calls"][0]["function"]["arguments"]) == {"city": "Paris"}
        assert result["usage_metadata"]["output_tokens"] == 20
