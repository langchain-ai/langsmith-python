"""Tests for the SSE exec transport (/execute/stream/{start,resume}).

Requests are served through httpx's MockTransport rather than pytest-httpx so
the tests hold whichever HTTPX backend the SDK selected.
"""

import asyncio
import importlib
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from threading import Event

import pytest

from langsmith import _features
from langsmith import utils as ls_utils
from langsmith._httpx import httpx
import langsmith
from langsmith.sandbox import (
    CommandTimeoutError,
    SandboxClient,
    Sandboxes,
    SandboxConnectionError,
    SandboxOperationError,
)
from langsmith.sandbox._async_client import AsyncSandboxClient
from langsmith.sandbox._async_sandbox import AsyncSandbox
from langsmith.sandbox._sandbox import Sandbox
from langsmith.sandbox._transport import RetryTransport
from langsmith.sandbox._sse_execute import _ChunkDecoder, _iter_sse, _stream_kwargs, connect_timeout, read_timeout

from ._sse_fixtures import SSE_HEADERS, out, sse_bytes, started

DATAPLANE = "https://sandbox-router.example.com/sb-123"
START_PATH = "/sb-123/execute/stream/start"
RESUME_PATH = "/sb-123/execute/stream/resume"


class Server:
    """Serves queued responses per path and records the requests."""

    def __init__(self) -> None:
        self.queued: dict[str, list[httpx.Response]] = {}
        self.requests: list[httpx.Request] = []

    def on(self, path: str, response: httpx.Response) -> None:
        self.queued.setdefault(path, []).append(response)

    def bodies(self) -> list[dict]:
        """The JSON request bodies, in order."""
        return [
            json.loads(request.content)
            for request in self.requests
            if request.headers.get("content-type") == "application/json"
        ]

    def stdin_writes(self) -> list[tuple[dict[str, str], bytes]]:
        """The raw stdin requests, as their query parameters and bodies."""
        writes = []
        for request in self.requests:
            if request.url.path.endswith("/execute/stream/stdin"):
                assert request.headers["content-type"] == "application/octet-stream"
                writes.append((dict(request.url.params), request.content))
        return writes

    def handle(self, request: httpx.Request) -> httpx.Response:
        self.requests.append(request)
        queue = self.queued.get(request.url.path)
        if not queue:
            return httpx.Response(500, json={"detail": {"message": "unexpected"}})
        # The last queued response answers every further request, so a retry
        # loop has something to read instead of failing on an empty queue.
        return queue.pop(0) if len(queue) > 1 else queue[0]


def sse(*events: tuple[str, object]) -> httpx.Response:
    return httpx.Response(200, content=sse_bytes(*events), headers=SSE_HEADERS)


@pytest.fixture(autouse=True)
def sse_feature(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv(_features.ENV_VAR, _features.SANDBOX_SSE_EXEC)


@pytest.fixture(autouse=True)
def no_backoff(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("langsmith.sandbox._sse_execute._resume_delay", lambda _: 0.0)


@pytest.fixture
def server() -> Server:
    return Server()


@pytest.fixture
def sandbox(server: Server):
    client = SandboxClient(api_endpoint="http://test-server:8080", api_key="test-key", max_retries=0)
    client._http = httpx.Client(transport=httpx.MockTransport(server.handle))
    return Sandbox.from_dict(
        data={"name": "test-sandbox", "dataplane_url": DATAPLANE},
        client=client,
        auto_delete=False,
    )


@pytest.fixture
def async_sandbox(server: Server):
    client = AsyncSandboxClient(api_endpoint="http://test-server:8080", api_key="test-key", max_retries=0)
    client._http = httpx.AsyncClient(transport=httpx.MockTransport(server.handle))
    return AsyncSandbox.from_dict(
        data={"name": "test-sandbox", "dataplane_url": DATAPLANE},
        client=client,
        auto_delete=False,
    )


class TestSSEParsing:
    def test_skips_comments_and_joins_multiline_data(self):
        lines = iter([": ping", "", "event: exit", "data: {", 'data: "a": 1}', ""])
        assert list(_iter_sse(lines)) == [("exit", '{\n"a": 1}')]

    def test_trailing_event_without_blank_line(self):
        lines = iter(["event: exit", "data: {}"])
        assert list(_iter_sse(lines)) == [("exit", "{}")]


class TestChunkDecoder:
    def test_multibyte_character_split_across_chunks(self):
        decoder = _ChunkDecoder()
        # "é" is 0xC3 0xA9, so the first chunk ends mid-character.
        assert decoder.feed(0, b"a\xc3") == (0, "a")
        assert decoder.feed(2, b"\xa9b") == (1, "éb")

    def test_holds_back_until_a_character_completes(self):
        decoder = _ChunkDecoder()
        assert decoder.feed(0, b"\xf0\x9f") is None
        assert decoder.feed(2, b"\x98\x80") == (0, "\U0001f600")

    def test_invalid_bytes_are_replaced_not_held(self):
        decoder = _ChunkDecoder()
        assert decoder.feed(0, b"a\xffb") == (0, "a�b")

    def test_flush_emits_a_character_the_stream_never_completed(self):
        decoder = _ChunkDecoder()
        assert decoder.feed(0, b"ab\xc3") == (0, "ab")

        assert decoder.flush() == (2, "�")

    def test_flush_is_idempotent_and_empty_when_nothing_is_held(self):
        decoder = _ChunkDecoder()
        assert decoder.flush() is None
        assert decoder.feed(0, b"\xc3") is None
        assert decoder.flush() == (0, "�")
        assert decoder.flush() is None


class TestRun:
    def test_close_requires_active_reader_to_stop(self, server: Server, sandbox):
        reading, release = Event(), Event()

        class Stream(httpx.SyncByteStream):
            def __iter__(self):
                reading.set()
                assert release.wait(5)
                yield sse_bytes(started(), ("exit", {"exit_code": 0}))

        response = httpx.Response(200, stream=Stream(), headers=SSE_HEADERS)
        server.on(RESUME_PATH, response)
        handle = sandbox.reconnect("cmd-1")
        with ThreadPoolExecutor(max_workers=1) as pool:
            pending = pool.submit(lambda: handle.result)
            try:
                assert reading.wait(5)
                with pytest.raises(SandboxOperationError, match="Stop reading"):
                    handle.close()
            finally:
                release.set()
            assert pending.result(timeout=5).exit_code == 0
        handle.close()
        assert response.is_closed

    def test_streams_output_and_exit(self, server: Server, sandbox):
        server.on(
            START_PATH,
            sse(
                started(),
                ("stdout", out(0, b"hello ")),
                ("stderr", out(0, b"warn")),
                ("stdout", out(6, b"world")),
                ("stream_end", {"stream": "stdout", "offset": 11}),
                ("stream_end", {"stream": "stderr", "offset": 4}),
                ("exit", {"exit_code": 0}),
            ),
        )

        result = sandbox.run("echo hi")

        assert result.stdout == "hello world"
        assert result.stderr == "warn"
        assert result.exit_code == 0

    def test_start_request_shape(self, server: Server, sandbox):
        server.on(START_PATH, sse(started(), ("exit", {"exit_code": 7})))

        assert sandbox.run("ls", timeout=30, ttl_seconds=90).exit_code == 7

        body = server.bodies()[0]
        assert body["command"] == "ls"
        assert body["timeout_seconds"] == 30
        assert body["ttl_seconds"] == 90
        assert body["command_id"]

    def test_run_config_is_forwarded(self, server: Server, sandbox):
        server.on(START_PATH, sse(started(), ("exit", {"exit_code": 0})))

        sandbox.run("ls", run_config={"user": "app", "work_dir": "/w"})

        assert server.bodies()[0]["run_config"] == {"user": "app", "work_dir": "/w"}

    def test_ack_required_resumes_from_reported_offsets(self, server: Server, sandbox):
        server.on(
            START_PATH,
            sse(
                started(),
                ("stdout", out(0, b"part-one ")),
                ("ack_required", {"stdout_offset": 9, "stderr_offset": 0}),
            ),
        )
        server.on(
            RESUME_PATH,
            sse(started(), ("stdout", out(9, b"part-two")), ("exit", {"exit_code": 0})),
        )

        result = sandbox.run("big")

        assert result.stdout == "part-one part-two"
        assert server.bodies()[1] == {
            "command_id": "cmd-1",
            "stdout_offset": 9,
            "stderr_offset": 0,
        }

    def test_a_resume_acks_only_emitted_bytes(self, server: Server, sandbox):
        euro = "€".encode()
        server.on(
            START_PATH,
            sse(
                started(),
                ("stdout", out(0, b"a" + euro[:1])),
                ("ack_required", {"stdout_offset": 2, "stderr_offset": 0}),
            ),
        )
        server.on(
            RESUME_PATH,
            sse(started(), ("stdout", out(1, euro + b"b")), ("exit", {"exit_code": 0})),
        )

        result = sandbox.run("big")

        assert result.stdout == "a€b"
        assert server.bodies()[1]["stdout_offset"] == 1

    def test_handle_iteration_hides_the_resume(self, server: Server, sandbox):
        server.on(
            START_PATH,
            sse(
                started(),
                ("stdout", out(0, b"a")),
                ("ack_required", {"stdout_offset": 1, "stderr_offset": 0}),
            ),
        )
        server.on(
            RESUME_PATH,
            sse(started(), ("stdout", out(1, b"b")), ("exit", {"exit_code": 0})),
        )

        handle = sandbox.run("big", wait=False)

        assert handle.command_id == "cmd-1"
        assert handle.pid == 42
        assert [chunk.data for chunk in handle] == ["a", "b"]
        assert handle.result.exit_code == 0

    def test_server_shutdown_error_resumes(self, server: Server, sandbox):
        server.on(
            START_PATH,
            sse(
                started(),
                ("stdout", out(0, b"a")),
                (
                    "error",
                    {"error": "shutting down", "error_type": "ServerShuttingDown"},
                ),
            ),
        )
        server.on(
            RESUME_PATH,
            sse(started(), ("stdout", out(1, b"b")), ("exit", {"exit_code": 0})),
        )

        assert sandbox.run("x").stdout == "ab"
        assert server.bodies()[1]["stdout_offset"] == 1

    def test_command_timeout_error_is_fatal(self, server: Server, sandbox):
        server.on(
            START_PATH,
            sse(
                started(),
                ("error", {"error": "timed out", "error_type": "CommandTimeout"}),
            ),
        )

        with pytest.raises(CommandTimeoutError):
            sandbox.run("sleep 999")

    def test_read_offset_unavailable_is_fatal(self, server: Server, sandbox):
        server.on(
            START_PATH,
            sse(
                started(),
                (
                    "error",
                    {
                        "error": "offset 5 is gone",
                        "error_type": "ReadOffsetUnavailable",
                    },
                ),
            ),
        )

        with pytest.raises(SandboxOperationError, match="offset 5 is gone"):
            sandbox.run("x")

    def test_trailing_partial_character_is_not_swallowed(self, server: Server, sandbox):
        """A command whose last byte starts a character it never finishes."""
        server.on(
            START_PATH,
            sse(
                started(),
                ("stdout", out(0, b"ab\xc3")),
                ("stream_end", {"stream": "stdout", "offset": 3}),
                ("exit", {"exit_code": 0}),
            ),
        )

        assert sandbox.run("x").stdout == "ab�"

    def test_acknowledgement_without_output_still_spends_the_budget(self, server: Server, sandbox):
        """A resume that only re-acknowledges must not retry forever."""
        server.on(START_PATH, sse(started(), ("stdout", out(0, b"a"))))
        server.on(RESUME_PATH, sse(started()))

        with pytest.raises(SandboxConnectionError, match="without an exit|giving up"):
            sandbox.run("x")

        # Bounded by the retry budget rather than looping on the ack.
        assert len(server.requests) <= 2 + 5

    def test_gives_up_after_repeated_truncated_streams(self, server: Server, sandbox):
        server.on(START_PATH, sse(started(), ("stdout", out(0, b"a"))))
        server.on(RESUME_PATH, sse())

        with pytest.raises(SandboxConnectionError, match="without an exit|giving up"):
            sandbox.run("x")

    def test_409_conflict_surfaces_the_server_message(self, server: Server, sandbox):
        server.on(
            START_PATH,
            httpx.Response(
                409,
                json={
                    "detail": {
                        "error": "TransportMismatch",
                        "message": "stream it on the exec WebSocket",
                    }
                },
            ),
        )

        with pytest.raises(Exception, match="stream it on the exec WebSocket"):
            sandbox.run("x")


class TestUnsupportedOptions:
    def test_pty_is_rejected_with_a_pointer_to_the_websocket(self, sandbox):
        with pytest.raises(ValueError, match="exec WebSocket"):
            sandbox.run("x", pty=True)

    def test_kill_on_disconnect_is_asked_of_the_sandbox(self, server: Server, sandbox):
        server.on(START_PATH, sse(started(), ("exit", {"exit_code": 0})))

        sandbox.run("x", kill_on_disconnect=True)

        assert server.bodies()[0]["kill_on_disconnect"] is True

    def test_send_input_raises_once_stdin_is_closed(self, server: Server, sandbox):
        server.on(START_PATH, sse(started(), ("exit", {"exit_code": 0})))

        handle = sandbox.run("x", wait=False)

        with pytest.raises(SandboxOperationError, match="stdin is closed"):
            handle.send_input("hi")
        assert server.bodies()[0].get("stdin_open") is None


STDIN_PATH = "/sb-123/execute/stream/stdin"
KILL_PATH = "/sb-123/execute/stream/kill"


def control_error(status: int, error_type: str, message: str) -> httpx.Response:
    return httpx.Response(status, json={"detail": {"error": error_type, "message": message}})


class TestStdinAndKill:
    def test_open_stdin_is_written_then_closed(self, server: Server, sandbox):
        server.on(START_PATH, sse(started(), ("stdout", out(0, b"hi")), ("exit", {"exit_code": 0})))
        server.on(STDIN_PATH, httpx.Response(200, json={"stdin_received": 2}))

        handle = sandbox.run("cat", wait=False, close_input=False, command_id="cmd-1")
        handle.send_input("hi")
        handle.close_input()

        assert handle.result.stdout == "hi"
        assert server.bodies()[0]["stdin_open"] is True
        assert server.stdin_writes() == [
            ({"command_id": "cmd-1"}, b"hi"),
            ({"command_id": "cmd-1", "close": "true"}, b""),
        ]

    def test_input_larger_than_a_request_is_split(self, monkeypatch: pytest.MonkeyPatch, server: Server, sandbox):
        monkeypatch.setattr("langsmith.sandbox._sse_execute._STDIN_CHUNK_BYTES", 2)
        server.on(START_PATH, sse(started(), ("exit", {"exit_code": 0})))
        server.on(STDIN_PATH, httpx.Response(200, json={"stdin_received": 0}))

        handle = sandbox.run("cat", wait=False, close_input=False, command_id="cmd-1")
        handle.send_input("abcde")

        assert [body for _, body in server.stdin_writes()] == [b"ab", b"cd", b"e"]

    def test_a_refused_write_raises(self, server: Server, sandbox):
        server.on(START_PATH, sse(started(), ("exit", {"exit_code": 0})))
        server.on(STDIN_PATH, control_error(409, "StdinUnavailable", "stdin is closed"))

        handle = sandbox.run("cat", wait=False, close_input=False)

        with pytest.raises(SandboxOperationError) as excinfo:
            handle.send_input("hi")
        assert excinfo.value.error_type == "StdinUnavailable"

    def test_a_write_the_process_did_not_read_is_not_retried(self, server: Server, sandbox):
        # Part of it may have been written: a retry could write that twice.
        sandbox._client._http = httpx.Client(
            transport=RetryTransport(max_retries=3, transport=httpx.MockTransport(server.handle))
        )
        server.on(START_PATH, sse(started(), ("exit", {"exit_code": 0})))
        server.on(STDIN_PATH, control_error(503, "StdinNotRead", "the process did not read its stdin in time"))

        handle = sandbox.run("cat", wait=False, close_input=False)

        with pytest.raises(SandboxOperationError) as excinfo:
            handle.send_input("hi")
        assert excinfo.value.error_type == "StdinNotRead"
        assert len(server.stdin_writes()) == 1

    def test_a_json_content_type_from_the_caller_stays_off_stdin(self, server: Server, sandbox):
        server.on(START_PATH, sse(started(), ("exit", {"exit_code": 0})))
        server.on(STDIN_PATH, httpx.Response(200, json={"stdin_received": 1}))

        handle = sandbox.run(
            "cat", wait=False, close_input=False, command_id="cmd-1", headers={"Content-Type": "application/json"}
        )
        handle.send_input("x")

        stdin = [request for request in server.requests if request.url.path == STDIN_PATH]
        assert stdin[0].headers.get_list("content-type") == ["application/octet-stream"]

    def test_kill_waits_for_the_exit(self, server: Server, sandbox):
        server.on(START_PATH, sse(started(), ("exit", {"exit_code": 137})))
        server.on(KILL_PATH, httpx.Response(200, json={"exit_code": 137}))

        handle = sandbox.run("sleep 100", wait=False, command_id="cmd-1")
        handle.kill()

        assert handle.result.exit_code == 137
        assert server.bodies()[1] == {"command_id": "cmd-1"}

    def test_kill_of_a_command_already_gone_does_nothing(self, server: Server, sandbox):
        server.on(START_PATH, sse(started(), ("exit", {"exit_code": 0})))
        server.on(KILL_PATH, control_error(404, "CommandNotFound", "gone"))

        sandbox.run("x", wait=False).kill()

    def test_reconnect_keeps_stdin_open_when_told(self, server: Server, sandbox):
        server.on(RESUME_PATH, sse(started(), ("exit", {"exit_code": 0})))
        server.on(STDIN_PATH, httpx.Response(200, json={"stdin_received": 1}))

        handle = sandbox.reconnect("cmd-1", stdin_closed=False)
        handle.send_input("x")

        assert server.stdin_writes() == [({"command_id": "cmd-1"}, b"x")]

    @pytest.mark.asyncio
    async def test_async_write_and_kill(self, server: Server, async_sandbox):
        server.on(START_PATH, sse(started(), ("exit", {"exit_code": 137})))
        server.on(STDIN_PATH, httpx.Response(200, json={"stdin_received": 2}))
        server.on(KILL_PATH, httpx.Response(200, json={"exit_code": 137}))

        handle = await async_sandbox.run("cat", wait=False, close_input=False)
        await handle.send_input("hi")
        await handle.kill()

        assert (await handle.result).exit_code == 137
        assert [request.url.path for request in server.requests[1:]] == [STDIN_PATH, KILL_PATH]


class TestReconnect:
    def test_resumes_at_the_given_offsets(self, server: Server, sandbox):
        server.on(
            RESUME_PATH,
            sse(started(), ("stdout", out(5, b"tail")), ("exit", {"exit_code": 0})),
        )

        handle = sandbox.reconnect("cmd-1", stdout_offset=5)

        assert handle.result.stdout == "tail"
        assert server.bodies()[0] == {
            "command_id": "cmd-1",
            "stdout_offset": 5,
            "stderr_offset": 0,
        }

    def test_missing_command_is_not_restarted(self, server: Server, sandbox):
        server.on(
            RESUME_PATH,
            httpx.Response(404, json={"detail": {"error": "CommandNotFound", "message": "gone"}}),
        )

        with pytest.raises(SandboxOperationError, match="Command not found: cmd-1"):
            sandbox.reconnect("cmd-1").result

        assert [request.url.path for request in server.requests] == [RESUME_PATH]

    def test_an_answered_start_is_never_sent_again(self, server: Server, sandbox):
        server.on(START_PATH, sse())
        server.on(
            RESUME_PATH,
            httpx.Response(404, json={"detail": {"error": "CommandNotFound", "message": "gone"}}),
        )

        with pytest.raises(SandboxOperationError, match="Command not found: cmd-1"):
            sandbox.run("echo once >> log", command_id="cmd-1")

        assert [request.url.path for request in server.requests] == [START_PATH, RESUME_PATH]

    def test_caller_supplied_command_id_sent_on_start(self, server: Server, sandbox):
        server.on(START_PATH, sse(started(command_id="custom-sse-1"), ("exit", {"exit_code": 0})))

        result = sandbox.run("x", command_id="custom-sse-1")

        assert result.exit_code == 0
        assert server.bodies()[0]["command_id"] == "custom-sse-1"


class TestAsyncRun:
    @pytest.mark.asyncio
    async def test_close_requires_active_reader_to_stop(self, server: Server, async_sandbox):
        reading, release = asyncio.Event(), asyncio.Event()

        class Stream(httpx.AsyncByteStream):
            async def __aiter__(self):
                reading.set()
                await asyncio.wait_for(release.wait(), timeout=5)
                yield sse_bytes(started(), ("exit", {"exit_code": 0}))

        response = httpx.Response(200, stream=Stream(), headers=SSE_HEADERS)
        server.on(RESUME_PATH, response)
        handle = await async_sandbox.reconnect("cmd-1")
        pending = asyncio.create_task(handle.result)
        try:
            await asyncio.wait_for(reading.wait(), timeout=5)
            with pytest.raises(SandboxOperationError, match="Stop reading"):
                await handle.aclose()
        finally:
            release.set()
            result = await asyncio.wait_for(pending, timeout=5)
        assert result.exit_code == 0
        await handle.aclose()
        assert response.is_closed

    @pytest.mark.asyncio
    async def test_streams_output_and_resumes(self, server: Server, async_sandbox):
        server.on(
            START_PATH,
            sse(
                started(),
                ("stdout", out(0, b"a")),
                ("ack_required", {"stdout_offset": 1, "stderr_offset": 0}),
            ),
        )
        server.on(
            RESUME_PATH,
            sse(started(), ("stdout", out(1, b"b")), ("exit", {"exit_code": 0})),
        )

        result = await async_sandbox.run("big")

        assert result.stdout == "ab"
        assert result.exit_code == 0

    @pytest.mark.asyncio
    async def test_handle_streams_chunks(self, server: Server, async_sandbox):
        server.on(
            START_PATH,
            sse(started(), ("stdout", out(0, b"hi")), ("exit", {"exit_code": 0})),
        )

        handle = await async_sandbox.run("x", wait=False)

        assert [chunk.data async for chunk in handle] == ["hi"]

    @pytest.mark.asyncio
    async def test_unsupported_option_rejected(self, async_sandbox):
        with pytest.raises(ValueError, match="exec WebSocket"):
            await async_sandbox.run("x", pty=True)


class TestTransportSelection:
    def test_missing_websockets_without_the_feature_raises(self, monkeypatch: pytest.MonkeyPatch, sandbox):
        monkeypatch.delenv(_features.ENV_VAR, raising=False)
        monkeypatch.setattr("langsmith.sandbox._ws_execute.WEBSOCKETS_AVAILABLE", False)

        with pytest.raises(ImportError) as excinfo:
            sandbox.run("x")

        assert "langsmith[sandbox]" in str(excinfo.value)
        assert "LANGSMITH_EXPERIMENTAL_FEATURES=sandbox_sse_exec" in str(excinfo.value)

    @pytest.mark.asyncio
    async def test_missing_websockets_without_the_feature_raises_async(
        self, monkeypatch: pytest.MonkeyPatch, async_sandbox
    ):
        monkeypatch.delenv(_features.ENV_VAR, raising=False)
        monkeypatch.setattr("langsmith.sandbox._ws_execute.WEBSOCKETS_AVAILABLE", False)

        with pytest.raises(ImportError, match="langsmith\\[sandbox\\]"):
            await async_sandbox.run("x")


class TestExecTransportOption:
    def sandbox_on(self, client, server: Server):
        client._http = httpx.Client(transport=httpx.MockTransport(server.handle))
        return Sandbox.from_dict(
            data={"name": "test-sandbox", "dataplane_url": DATAPLANE}, client=client, auto_delete=False
        )

    def test_sandboxes_always_use_sse(self, monkeypatch: pytest.MonkeyPatch, server: Server):
        monkeypatch.setenv(_features.ENV_VAR, "no" + _features.SANDBOX_SSE_EXEC)
        monkeypatch.setattr("langsmith.sandbox._ws_execute.WEBSOCKETS_AVAILABLE", False)
        server.on(START_PATH, sse(started(), ("exit", {"exit_code": 0})))
        client = Sandboxes(api_endpoint="http://test-server:8080", api_key="test-key", max_retries=0)

        assert self.sandbox_on(client, server).run("x").exit_code == 0
        assert client.to_async()._exec_transport == "sse"

    def test_sandboxes_take_no_exec_transport(self):
        with pytest.raises(TypeError, match="exec_transport"):
            Sandboxes(api_endpoint="http://test-server:8080", api_key="test-key", exec_transport="websocket")  # type: ignore[call-arg]

    def test_sandbox_client_runs_sse_when_asked(self, monkeypatch: pytest.MonkeyPatch, server: Server):
        monkeypatch.delenv(_features.ENV_VAR, raising=False)
        server.on(START_PATH, sse(started(), ("exit", {"exit_code": 0})))
        client = SandboxClient(
            api_endpoint="http://test-server:8080", api_key="test-key", max_retries=0, exec_transport="sse"
        )

        assert self.sandbox_on(client, server).run("x").exit_code == 0

    def test_sandbox_client_defaults_to_the_websocket(self, monkeypatch: pytest.MonkeyPatch, server: Server):
        monkeypatch.delenv(_features.ENV_VAR, raising=False)
        monkeypatch.setattr("langsmith.sandbox._ws_execute.WEBSOCKETS_AVAILABLE", False)
        client = SandboxClient(api_endpoint="http://test-server:8080", api_key="test-key", max_retries=0)

        with pytest.raises(ImportError, match="langsmith\\[sandbox\\]"):
            self.sandbox_on(client, server).run("x")
        assert server.requests == []

    def test_websocket_overrides_the_feature(self, monkeypatch: pytest.MonkeyPatch, server: Server):
        monkeypatch.setattr("langsmith.sandbox._ws_execute.WEBSOCKETS_AVAILABLE", False)
        client = SandboxClient(
            api_endpoint="http://test-server:8080", api_key="test-key", max_retries=0, exec_transport="websocket"
        )

        with pytest.raises(ImportError, match="langsmith\\[sandbox\\]"):
            self.sandbox_on(client, server).run("x")
        assert server.requests == []

    @pytest.mark.asyncio
    async def test_async_sandbox_client_runs_sse_when_asked(self, monkeypatch: pytest.MonkeyPatch, server: Server):
        monkeypatch.delenv(_features.ENV_VAR, raising=False)
        server.on(START_PATH, sse(started(), ("exit", {"exit_code": 0})))
        client = AsyncSandboxClient(
            api_endpoint="http://test-server:8080", api_key="test-key", max_retries=0, exec_transport="sse"
        )
        client._http = httpx.AsyncClient(transport=httpx.MockTransport(server.handle))
        box = AsyncSandbox.from_dict(
            data={"name": "test-sandbox", "dataplane_url": DATAPLANE}, client=client, auto_delete=False
        )

        assert (await box.run("x")).exit_code == 0

    def test_unknown_transport_is_rejected(self):
        with pytest.raises(ValueError, match="exec_transport"):
            SandboxClient(api_endpoint="http://test-server:8080", api_key="test-key", exec_transport="grpc")  # type: ignore[arg-type]

    def test_conversion_keeps_the_transport(self):
        client = SandboxClient(api_endpoint="http://test-server:8080", api_key="test-key", exec_transport="websocket")

        assert client.to_async().to_sync()._exec_transport == "websocket"

    def test_sse_never_imports_the_websocket_transport(self, monkeypatch: pytest.MonkeyPatch, server: Server):
        """The SDK imports and runs commands with websockets and the WebSocket transport unimportable."""
        monkeypatch.delenv(_features.ENV_VAR, raising=False)
        monkeypatch.setattr(langsmith, "sandbox", langsmith.sandbox)
        for name in list(sys.modules):
            if name == "langsmith.sandbox" or name.startswith("langsmith.sandbox."):
                monkeypatch.delitem(sys.modules, name)
            elif name == "websockets" or name.startswith("websockets."):
                monkeypatch.setitem(sys.modules, name, None)
        monkeypatch.setitem(sys.modules, "websockets", None)
        monkeypatch.setitem(sys.modules, "langsmith.sandbox._ws_execute", None)
        fresh = importlib.import_module("langsmith.sandbox")
        fresh_sandbox = importlib.import_module("langsmith.sandbox._sandbox")
        server.on(START_PATH, sse(started(), ("stdout", out(0, b"hi")), ("exit", {"exit_code": 0})))
        server.on(RESUME_PATH, sse(started(), ("exit", {"exit_code": 0})))
        server.on(STDIN_PATH, httpx.Response(200, json={"stdin_received": 2}))
        server.on(KILL_PATH, httpx.Response(200, json={"exit_code": 0}))
        client = fresh.Sandboxes(api_endpoint="http://test-server:8080", api_key="test-key", max_retries=0)
        client._http = httpx.Client(transport=httpx.MockTransport(server.handle))
        box = fresh_sandbox.Sandbox.from_dict(
            data={"name": "test-sandbox", "dataplane_url": DATAPLANE}, client=client, auto_delete=False
        )

        handle = box.run("cat", wait=False, close_input=False)
        handle.send_input("hi")
        handle.close_input()
        handle.kill()
        assert handle.result.stdout == "hi"
        assert box.reconnect("cmd-1").result.exit_code == 0
        assert sys.modules["langsmith.sandbox._ws_execute"] is None


class TestFeatureFlags:
    def test_off_by_default(self, monkeypatch: pytest.MonkeyPatch):
        monkeypatch.delenv(_features.ENV_VAR, raising=False)
        assert not _features.enabled(_features.SANDBOX_SSE_EXEC)

    @pytest.mark.parametrize("value", ["sandbox_sse_exec", "sandbox-sse-exec", " SANDBOX_SSE_EXEC , "])
    def test_enabled_by_name(self, monkeypatch: pytest.MonkeyPatch, value):
        monkeypatch.setenv(_features.ENV_VAR, value)
        assert _features.enabled(_features.SANDBOX_SSE_EXEC)

    def test_no_prefix_disables(self, monkeypatch: pytest.MonkeyPatch):
        monkeypatch.setenv(_features.ENV_VAR, "sandbox_sse_exec,nosandbox_sse_exec")
        assert not _features.enabled(_features.SANDBOX_SSE_EXEC)

    def test_unknown_name_warns_and_is_ignored(self, monkeypatch: pytest.MonkeyPatch, caplog):
        monkeypatch.setenv(_features.ENV_VAR, "not_a_feature,sandbox_sse_exec")

        assert _features.enabled(_features.SANDBOX_SSE_EXEC)
        assert "not_a_feature" in caplog.text


class TestTimeouts:
    @pytest.fixture(autouse=True)
    def _fresh_env(self, monkeypatch: pytest.MonkeyPatch):
        for name in ("SANDBOX_SSE_TIMEOUT_READ", "SANDBOX_SSE_TIMEOUT_CONNECT"):
            monkeypatch.delenv(f"LANGSMITH_{name}", raising=False)
            monkeypatch.delenv(f"LANGCHAIN_{name}", raising=False)
        ls_utils.get_env_var.cache_clear()
        yield
        ls_utils.get_env_var.cache_clear()

    def test_defaults(self):
        assert read_timeout() == 60.0
        assert connect_timeout() == 30.0

    def test_connect_override_reaches_the_request(self, monkeypatch: pytest.MonkeyPatch):
        monkeypatch.setenv("LANGSMITH_SANDBOX_SSE_TIMEOUT_CONNECT", "5")

        timeout = _stream_kwargs({}, None)["timeout"]

        assert timeout.connect == 5.0
        assert timeout.read == 60.0

    @pytest.mark.parametrize("value", ["0", "-1"])
    def test_non_positive_disables(self, monkeypatch: pytest.MonkeyPatch, value):
        monkeypatch.setenv("LANGSMITH_SANDBOX_SSE_TIMEOUT_CONNECT", value)
        assert connect_timeout() is None

    def test_invalid_value_warns_and_uses_default(self, monkeypatch: pytest.MonkeyPatch, caplog):
        monkeypatch.setenv("LANGSMITH_SANDBOX_SSE_TIMEOUT_CONNECT", "soon")

        assert connect_timeout() == 30.0
        assert "LANGSMITH_SANDBOX_SSE_TIMEOUT_CONNECT" in caplog.text
