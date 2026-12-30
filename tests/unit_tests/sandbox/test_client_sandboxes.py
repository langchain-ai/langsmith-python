"""``client.sandboxes`` (async on both main clients), its sync form, and the deprecated sandbox clients."""

from __future__ import annotations

import datetime
import json
import threading
import warnings
from pathlib import Path
from typing import Any, Optional
from unittest.mock import patch

import pytest
from pytest_httpx import HTTPXMock
from typing_extensions import assert_type

from langsmith import AsyncClient, Client, _features
from langsmith import schemas as ls_schemas
from langsmith import utils as ls_utils
from langsmith._internal._beta_decorator import LangSmithDeprecationWarning
from langsmith.resources.sandboxes.boxes import AsyncBoxesResource, BoxesResource
from langsmith.resources.sandboxes.registries import RegistriesResource
from langsmith.resources.sandboxes.sandboxes import (
    AsyncSandboxesResource,
    SandboxesResource,
    SandboxesResourceWithRawResponse,
)
from langsmith.sandbox import AsyncSandboxClient, AsyncSandboxes, SandboxClient, Sandboxes, _deprecation
from langsmith.sandbox._async_sandbox import AsyncSandbox
from langsmith.sandbox._sandbox import Sandbox

from ._sse_fixtures import SSE_HEADERS, exited, sse_bytes, started

API = "https://ls.example.com"
SANDBOX_API = f"{API}/api/v2/sandboxes"
DATAPLANE = "https://box-1.dataplane.example.net"
BOX = {"name": "box", "id": "0190a1b2-0000-7000-8000-000000000001", "dataplane_url": DATAPLANE, "status": "ready"}
INFO = ls_schemas.LangSmithInfo()
START = f"{DATAPLANE}/execute/stream/start"


def _expiry(seconds: int) -> str:
    when = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(seconds=seconds)
    return when.isoformat().replace("+00:00", "Z")


@pytest.fixture
def config_path(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Path:
    for name in ("API_KEY", "ENDPOINT", "WORKSPACE_ID"):
        for namespace in ("LANGSMITH", "LANGCHAIN"):
            monkeypatch.delenv(f"{namespace}_{name}", raising=False)
    path = tmp_path / "config.json"
    monkeypatch.setenv("LANGSMITH_CONFIG_FILE", str(path))
    ls_utils.get_env_var.cache_clear()
    return path


@pytest.fixture
def expired_profile(config_path: Path) -> Path:
    """A signed-in profile on ``API`` whose access token is due for renewal."""
    profile = {
        "api_url": API,
        "workspace_id": "workspace-1",
        "oauth": {"access_token": "token-0", "refresh_token": "refresh-0", "expires_at": _expiry(-5)},
    }
    config_path.write_text(json.dumps({"current_profile": "dev", "profiles": {"dev": profile}}), encoding="utf-8")
    return config_path


@pytest.fixture
def renewals() -> Any:
    """Count token renewals; each returns a token that is already due for the next one."""
    issued: list[str] = []

    def renew(api_url: Optional[str], refresh_token: str, **_: Any) -> dict[str, Any]:
        issued.append(refresh_token)
        n = len(issued)
        return {"access_token": f"token-{n}", "refresh_token": f"refresh-{n}", "expires_in": 1}

    with patch("langsmith._internal._profiles._refresh_profile_oauth_token", side_effect=renew):
        yield issued


def _async_client(**kwargs: Any) -> AsyncClient:
    client = AsyncClient(**kwargs)
    client._info = INFO  # keep the backend version check off the network
    return client


def _auth_of(request: Any) -> tuple[Optional[str], Optional[str]]:
    return request.headers.get("authorization"), request.headers.get("x-api-key")


# --- the sync client ------------------------------------------------------------------


async def test_sync_client_gives_an_async_surface_like_its_other_resources(
    config_path: Path, httpx_mock: HTTPXMock
) -> None:
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes", json={"sandboxes": [BOX]})
    httpx_mock.add_response(url=f"{SANDBOX_API}/usage", json={})
    client = Client(api_url=API, api_key="the-key", workspace_id="workspace-1", info=INFO)

    sandboxes = client.sandboxes
    listed = await sandboxes.list_sandboxes()
    await sandboxes.retrieve_usage()  # awaited, as before this surface existed

    assert type(sandboxes) is AsyncSandboxes
    assert client.sandboxes is sandboxes
    assert isinstance(sandboxes.boxes, AsyncBoxesResource)
    assert [type(sandbox) for sandbox in listed] == [AsyncSandbox]
    for request in httpx_mock.get_requests():
        assert _auth_of(request) == (None, "the-key")
        assert request.headers["x-tenant-id"] == "workspace-1"


def test_sync_surface_of_a_client(config_path: Path, httpx_mock: HTTPXMock) -> None:
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes", json={"sandboxes": [BOX]})
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes", json={"sandboxes": [BOX]})
    httpx_mock.add_response(url=f"{SANDBOX_API}/usage", json={})
    client = Client(api_url=API, api_key="the-key", workspace_id="workspace-1", info=INFO)

    converted = client.sandboxes.to_sync()
    constructed = Sandboxes(client=client)
    listed = converted.list_sandboxes() + constructed.list_sandboxes()
    usage = constructed.retrieve_usage()

    assert type(converted) is Sandboxes
    assert isinstance(constructed.boxes, BoxesResource)
    assert not hasattr(usage, "__await__")
    assert [type(sandbox) for sandbox in listed] == [Sandbox, Sandbox]
    for request in httpx_mock.get_requests():
        assert _auth_of(request) == (None, "the-key")
        assert request.headers["x-tenant-id"] == "workspace-1"


def test_sync_surface_uses_the_profile_per_request(
    expired_profile: Path, renewals: list[str], httpx_mock: HTTPXMock
) -> None:
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes", json={"sandboxes": []})
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes", json={"sandboxes": []})
    sandboxes = Sandboxes(client=Client(info=INFO))

    sandboxes.list_sandboxes()
    sandboxes.list_sandboxes()

    first, second = httpx_mock.get_requests()
    assert first.headers["authorization"] != second.headers["authorization"]
    assert {first.headers["authorization"], second.headers["authorization"]} <= {
        f"Bearer token-{n}" for n in range(1, len(renewals) + 1)
    }
    assert first.headers["x-tenant-id"] == "workspace-1"


def _serve_exec_starts(httpx_mock: HTTPXMock, count: int) -> None:
    for _ in range(count):
        httpx_mock.add_response(url=START, content=sse_bytes(started(), exited()), headers=SSE_HEADERS)


def _exec_starts(httpx_mock: HTTPXMock) -> list[Any]:
    return [request for request in httpx_mock.get_requests() if str(request.url) == START]


def test_sync_exec_reads_the_token_per_request(
    expired_profile: Path, renewals: list[str], httpx_mock: HTTPXMock
) -> None:
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes/box", json=BOX)
    _serve_exec_starts(httpx_mock, 2)
    sandbox = Sandboxes(client=Client(info=INFO)).get_sandbox("box")

    for _ in range(2):
        assert sandbox.run("true").exit_code == 0

    first, second = _exec_starts(httpx_mock)
    assert first.headers["authorization"].startswith("Bearer token-")
    assert second.headers["authorization"].startswith("Bearer token-")
    assert first.headers["authorization"] != second.headers["authorization"]
    assert first.headers["x-tenant-id"] == "workspace-1"


def test_sync_exec_sends_the_clients_key(config_path: Path, httpx_mock: HTTPXMock) -> None:
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes/box", json=BOX)
    _serve_exec_starts(httpx_mock, 1)
    client = Client(api_url=API, api_key="the-key", info=INFO)

    sandbox = Sandboxes(client=client).get_sandbox("box")
    assert sandbox.run("true").exit_code == 0

    (start,) = _exec_starts(httpx_mock)
    assert start.headers["x-api-key"] == "the-key"


def test_surface_runs_commands_over_sse_whatever_the_feature_says(
    config_path: Path, httpx_mock: HTTPXMock, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv(_features.ENV_VAR, "no" + _features.SANDBOX_SSE_EXEC)
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes/box", json=BOX)
    _serve_exec_starts(httpx_mock, 1)
    client = Client(api_url=API, api_key="the-key", info=INFO)

    with patch("langsmith.sandbox._ws_execute.run_ws_stream") as run_ws_stream:
        assert Sandboxes(client=client).get_sandbox("box").run("true").exit_code == 0

    run_ws_stream.assert_not_called()
    assert len(_exec_starts(httpx_mock)) == 1


def test_surface_does_not_close_its_client(config_path: Path, httpx_mock: HTTPXMock) -> None:
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes", json={"sandboxes": []})
    httpx_mock.add_response(url=f"{SANDBOX_API}/usage", json={})
    client = Client(api_url=API, api_key="the-key", info=INFO)

    with Sandboxes(client=client, timeout=30.0) as sandboxes:
        sandboxes.list_sandboxes()

    Sandboxes(client=client).retrieve_usage()  # the client's own API still works


# --- the async client -----------------------------------------------------------------


async def test_async_client_gives_an_async_surface(config_path: Path, httpx_mock: HTTPXMock) -> None:
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes", json={"sandboxes": [BOX]})
    httpx_mock.add_response(url=f"{SANDBOX_API}/usage", json={})
    client = _async_client(api_url=API, api_key="the-key", workspace_id="workspace-1")

    sandboxes = client.sandboxes
    listed = await sandboxes.list_sandboxes()
    await sandboxes.retrieve_usage()

    assert type(sandboxes) is AsyncSandboxes
    assert client.sandboxes is sandboxes
    assert isinstance(sandboxes.boxes, AsyncBoxesResource)
    assert [type(sandbox) for sandbox in listed] == [AsyncSandbox]
    for request in httpx_mock.get_requests():
        assert _auth_of(request) == (None, "the-key")
        assert request.headers["x-tenant-id"] == "workspace-1"
    await client.aclose()


async def test_async_surface_uses_the_profile_per_request(
    expired_profile: Path, renewals: list[str], httpx_mock: HTTPXMock
) -> None:
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes/box", json=BOX)
    client = _async_client(prefer_profile_auth=True)

    _serve_exec_starts(httpx_mock, 2)

    sandbox = await client.sandboxes.get_sandbox("box")
    for _ in range(2):
        assert (await sandbox.run("true")).exit_code == 0

    request = httpx_mock.get_requests()[0]
    assert request.headers["authorization"].startswith("Bearer token-")
    assert request.headers["x-tenant-id"] == "workspace-1"
    first, second = _exec_starts(httpx_mock)
    assert first.headers["authorization"].startswith("Bearer token-")
    assert first.headers["authorization"] != second.headers["authorization"]
    assert first.headers["authorization"] != request.headers["authorization"]
    await client.aclose()


async def test_async_surface_converts_to_a_sync_one(config_path: Path, httpx_mock: HTTPXMock) -> None:
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes", json={"sandboxes": []})
    client = _async_client(api_url=API, api_key="the-key")

    with client.sandboxes.to_sync() as sandboxes:
        sandboxes.list_sandboxes()

    assert type(sandboxes) is Sandboxes
    assert httpx_mock.get_requests()[0].headers["x-api-key"] == "the-key"
    await client.aclose()


# --- the generated types --------------------------------------------------------------


async def test_surfaces_are_the_generated_resources(config_path: Path) -> None:
    client = Client(api_url=API, api_key="the-key", info=INFO)
    async_client = _async_client(api_url=API, api_key="the-key")

    # Checked by mypy and pyright: `sandboxes` keeps the generated type it had on both clients,
    # and the sync form is the generated sync resource.
    on_sync_client: AsyncSandboxesResource = client.sandboxes
    on_async_client: AsyncSandboxesResource = async_client.sandboxes
    sync_resource: SandboxesResource = client.sandboxes.to_sync()
    assert_type(client.sandboxes.boxes, AsyncBoxesResource)
    assert_type(async_client.sandboxes.boxes, AsyncBoxesResource)
    assert_type(sync_resource.boxes, BoxesResource)
    assert_type(Sandboxes(client=client).registries, RegistriesResource)
    assert_type(Sandboxes(client=client).with_raw_response, SandboxesResourceWithRawResponse)

    assert isinstance(on_sync_client, AsyncSandboxesResource)
    assert isinstance(on_async_client, AsyncSandboxesResource)
    assert isinstance(sync_resource, SandboxesResource)
    assert isinstance(SandboxClient(api_endpoint=SANDBOX_API, api_key="the-key"), SandboxesResource)
    # Generated members are inherited, not forwarded.
    assert "boxes" not in vars(Sandboxes) and "__getattr__" not in vars(Sandboxes)
    assert "boxes" not in vars(AsyncSandboxes) and "__getattr__" not in vars(AsyncSandboxes)
    await async_client.aclose()


# --- closing the main client ----------------------------------------------------------


async def test_async_client_closes_the_pools_its_sandboxes_used(config_path: Path, httpx_mock: HTTPXMock) -> None:
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes", json={"sandboxes": []}, is_reusable=True)

    async with _async_client(api_url=API, api_key="the-key") as client:
        await client.sandboxes.list_sandboxes()
        client.sandboxes.to_sync().list_sandboxes()
        api, api_sync = client._langsmith_api, client._langsmith_api_sync
        assert api_sync is not None and not api.is_closed() and not api_sync.is_closed()

    assert api.is_closed() and api_sync.is_closed()
    assert client._langsmith_api_sync is None


def test_sync_client_closes_the_pool_its_sync_sandboxes_used(config_path: Path, httpx_mock: HTTPXMock) -> None:
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes", json={"sandboxes": []}, is_reusable=True)
    client = Client(api_url=API, api_key="the-key", info=INFO)
    Sandboxes(client=client).list_sandboxes()
    api_sync = client._get_langsmith_api_sync()

    client.close(timeout=0)

    assert api_sync.is_closed()
    # Like its session, a closed client reconnects, for surfaces made after the close.
    after = Sandboxes(client=client)
    after.list_sandboxes()
    assert after._client is client._get_langsmith_api_sync() is not api_sync


async def test_closing_a_surface_leaves_a_passed_async_client_open(config_path: Path, httpx_mock: HTTPXMock) -> None:
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes", json={"sandboxes": []}, is_reusable=True)
    client = _async_client(api_url=API, api_key="the-key")

    async with AsyncSandboxes(client=client) as sandboxes:
        await sandboxes.list_sandboxes()
    with client.sandboxes.to_sync() as sync_sandboxes:
        sync_sandboxes.list_sandboxes()

    assert not client._langsmith_api.is_closed()
    assert client._langsmith_api_sync is not None and not client._langsmith_api_sync.is_closed()
    await client.aclose()


# --- raw and streaming responses ------------------------------------------------------

OTHER_API = "https://other.example.com"


def test_raw_and_streaming_registries_stay_on_the_wrapped_client(config_path: Path, httpx_mock: HTTPXMock) -> None:
    httpx_mock.add_response(url=f"{SANDBOX_API}/registries/build-images", json={}, is_reusable=True)
    client = Client(api_url=API, api_key="main-key", info=INFO)
    sandboxes = Sandboxes(client=client, api_endpoint=f"{OTHER_API}/api/v2/sandboxes", api_key="other-key")

    sandboxes.with_raw_response.registries.delete("build-images")
    with sandboxes.with_streaming_response.registries.delete("build-images"):
        pass

    requests = httpx_mock.get_requests()
    assert [str(r.url) for r in requests] == [f"{SANDBOX_API}/registries/build-images"] * 2
    assert {r.headers["x-api-key"] for r in requests} == {"main-key"}


async def test_async_raw_and_streaming_registries_stay_on_the_wrapped_client(
    config_path: Path, httpx_mock: HTTPXMock
) -> None:
    httpx_mock.add_response(url=f"{SANDBOX_API}/registries/build-images", json={}, is_reusable=True)
    client = _async_client(api_url=API, api_key="main-key")
    sandboxes = AsyncSandboxes(client=client, api_endpoint=f"{OTHER_API}/api/v2/sandboxes", api_key="other-key")

    await sandboxes.with_raw_response.registries.delete("build-images")
    async with sandboxes.with_streaming_response.registries.delete("build-images"):
        pass

    requests = httpx_mock.get_requests()
    assert [str(r.url) for r in requests] == [f"{SANDBOX_API}/registries/build-images"] * 2
    assert {r.headers["x-api-key"] for r in requests} == {"main-key"}
    await client.aclose()


# --- the deprecated clients -----------------------------------------------------------


@pytest.fixture
def fresh_deprecations(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(_deprecation, "_warned", set())


@pytest.mark.parametrize(
    "deprecated, replacement",
    [(SandboxClient, "langsmith.sandbox.Sandboxes"), (AsyncSandboxClient, "langsmith.Client().sandboxes")],
)
def test_deprecated_client_warns_once_and_names_the_replacement(
    fresh_deprecations: None, deprecated: Any, replacement: str
) -> None:
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        deprecated(api_endpoint=SANDBOX_API, api_key="the-key")
        deprecated(api_endpoint=SANDBOX_API, api_key="the-key")

    deprecations = [w for w in caught if issubclass(w.category, LangSmithDeprecationWarning)]
    assert len(deprecations) == 1
    assert deprecated.__name__ in str(deprecations[0].message)
    assert replacement in str(deprecations[0].message)
    assert deprecations[0].filename == __file__  # points at the caller


def test_the_surface_and_conversions_do_not_warn(fresh_deprecations: None, config_path: Path) -> None:
    with warnings.catch_warnings():
        warnings.simplefilter("error", LangSmithDeprecationWarning)
        client = Client(api_url=API, api_key="the-key", info=INFO)
        assert type(client.sandboxes) is AsyncSandboxes
        assert type(client.sandboxes.to_sync()) is Sandboxes
        assert type(Sandboxes(client=client).to_async().to_sync()) is Sandboxes


def test_deprecated_clients_are_the_surface_and_convert_to_each_other(config_path: Path) -> None:
    client = SandboxClient(api_endpoint=SANDBOX_API, api_key="the-key")
    converted = client.to_async()

    assert isinstance(client, Sandboxes)
    assert type(converted) is AsyncSandboxClient
    assert isinstance(converted, AsyncSandboxes)
    assert type(converted.to_sync()) is SandboxClient
    assert repr(client) == f"SandboxClient (API URL: {SANDBOX_API})"
    assert repr(converted) == f"AsyncSandboxClient (API URL: {SANDBOX_API})"


def test_deprecated_client_survives_warnings_as_errors_after_the_first(
    fresh_deprecations: None, config_path: Path
) -> None:
    with warnings.catch_warnings():
        warnings.simplefilter("error", LangSmithDeprecationWarning)
        with pytest.raises(LangSmithDeprecationWarning):
            SandboxClient(api_endpoint=SANDBOX_API, api_key="the-key")
        SandboxClient(api_endpoint=SANDBOX_API, api_key="the-key").close()


# --- the client a sandbox client constructs for itself ---


def _new_threads_settle(before: set[threading.Thread]) -> int:
    """Threads started since ``before`` that outlive a moment for collection to run.

    Comparing counts instead would also see threads that earlier tests left behind end.
    """
    import gc
    import time

    deadline = time.monotonic() + 5
    while (new := set(threading.enumerate()) - before) and time.monotonic() < deadline:
        gc.collect()
        time.sleep(0.05)
    return len(new)


@pytest.mark.parametrize(
    "use",
    [
        lambda: Sandboxes(api_key="k", api_endpoint=SANDBOX_API),
        lambda: Sandboxes(api_key="k", api_endpoint=SANDBOX_API).close(),
        lambda: AsyncSandboxes(api_key="k", api_endpoint=SANDBOX_API),
        lambda: AsyncSandboxes(api_key="k", api_endpoint=SANDBOX_API).to_sync(),
        lambda: AsyncSandboxes(api_key="k", api_endpoint=SANDBOX_API).to_sync().close(),
        lambda: Sandboxes(api_key="k", api_endpoint=SANDBOX_API).to_async(),
    ],
    ids=["sync-dropped", "sync-closed", "async-dropped", "to_sync-dropped", "to_sync-closed", "to_async-dropped"],
)
def test_own_client_leaves_no_thread_behind(use: Any) -> None:
    before = set(threading.enumerate())
    for _ in range(3):
        use()
    assert _new_threads_settle(before) == 0


def test_own_client_starts_no_tracing_thread() -> None:
    with Sandboxes(api_key="k", api_endpoint=SANDBOX_API) as sandboxes:
        assert sandboxes._ls_client.tracing_queue is None


def _closes(spy: Any, client: Any) -> int:
    """How many times ``Client.close`` was called on ``client``."""
    return sum(1 for call in spy.call_args_list if call.args[0] is client)


async def test_resources_from_a_dropped_source_still_send_after_its_conversion_closes(httpx_mock: HTTPXMock) -> None:
    import gc

    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes/box", json=BOX)
    source = Sandboxes(api_key="k", api_endpoint=SANDBOX_API)
    boxes = source.boxes
    converted = source.to_async()
    del source
    gc.collect()
    await converted.aclose()

    assert boxes.retrieve("box").name == "box"


def test_a_collected_holder_never_closes_the_own_client() -> None:
    import gc

    sandboxes = Sandboxes(api_key="k", api_endpoint=SANDBOX_API)
    own = sandboxes._ls_client
    with patch.object(Client, "close", autospec=True, side_effect=Client.close) as close:
        converted = sandboxes.to_async()
        del sandboxes, converted
        gc.collect()
        assert _closes(close, own) == 0


def test_resources_from_a_dropped_sandbox_client_still_send(httpx_mock: HTTPXMock) -> None:
    import gc

    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes/box", json=BOX)
    boxes = Sandboxes(api_key="k", api_endpoint=SANDBOX_API).boxes
    gc.collect()  # the sandbox client is gone; its resource is not

    assert boxes.retrieve("box").name == "box"
    assert httpx_mock.get_requests()[0].headers["x-api-key"] == "k"


async def test_resources_from_a_dropped_async_sandbox_client_still_send(httpx_mock: HTTPXMock) -> None:
    import asyncio
    import gc

    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes/box", json=BOX)
    boxes = AsyncSandboxes(api_key="k", api_endpoint=SANDBOX_API).boxes
    gc.collect()
    await asyncio.sleep(0)  # let any cleanup the collector scheduled run

    assert (await boxes.retrieve("box")).name == "box"


def test_a_dropped_own_client_is_collected() -> None:
    import gc
    import weakref

    own = weakref.ref(Sandboxes(api_key="k", api_endpoint=SANDBOX_API)._ls_client)
    gc.collect()
    assert own() is None


def test_own_client_holds_no_process_wide_state() -> None:
    with Sandboxes(api_key="k", api_endpoint=SANDBOX_API) as sandboxes:
        own = sandboxes._ls_client
        assert own._cache is None  # closing it must not stop the shared prompt cache's refresh
        assert own._atexit_handler is None  # nothing pins its session until exit


def test_passed_client_is_never_closed_by_a_converted_client() -> None:
    import gc

    client = Client(api_url=API, api_key="k", info=INFO, auto_batch_tracing=False)
    sandboxes = Sandboxes(client=client)
    converted = sandboxes.to_async()
    with patch.object(Client, "close", autospec=True, side_effect=Client.close) as close:
        sandboxes.close()
        del converted
        gc.collect()
        assert _closes(close, client) == 0
    client.close()
