"""Sandbox clients work through a ``langsmith.Client`` and, without an API key, sign in as it does."""

from __future__ import annotations

import datetime
import json
import logging
from pathlib import Path
from typing import Any, Optional
from unittest.mock import MagicMock, patch

import pytest
from pytest_httpx import HTTPXMock

from langsmith import Client
from langsmith import utils as ls_utils
from langsmith.sandbox import AsyncSandboxClient, SandboxClient
from langsmith.sandbox._async_sandbox import AsyncSandbox
from langsmith.sandbox._sandbox import Sandbox
from langsmith.sandbox._tunnel import Tunnel

PROFILE_API = "https://profile.example.com"
SANDBOX_API = f"{PROFILE_API}/api/v2/sandboxes"
DATAPLANE = "https://box-1.dataplane.example.net"
BOX = {"name": "box", "id": "0190a1b2-0000-7000-8000-000000000001", "dataplane_url": DATAPLANE, "status": "ready"}


def _expiry(seconds: int) -> str:
    when = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(seconds=seconds)
    return when.isoformat().replace("+00:00", "Z")


def _write_profile(path: Path, **profile: Any) -> None:
    profile.setdefault("api_url", PROFILE_API)
    path.write_text(json.dumps({"current_profile": "dev", "profiles": {"dev": profile}}), encoding="utf-8")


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
def oauth_profile(config_path: Path) -> Path:
    """A signed-in profile whose access token is good for an hour."""
    _write_profile(
        config_path,
        workspace_id="workspace-1",
        oauth={"access_token": "token-0", "refresh_token": "refresh-0", "expires_at": _expiry(3600)},
    )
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


def _auth_of(request: Any) -> tuple[Optional[str], Optional[str]]:
    return request.headers.get("authorization"), request.headers.get("x-api-key")


# --- which credentials are used -------------------------------------------------------


@pytest.mark.parametrize("key_from", ["argument", "environment"])
def test_api_key_wins_over_profile(
    oauth_profile: Path, monkeypatch: pytest.MonkeyPatch, httpx_mock: HTTPXMock, key_from: str
) -> None:
    if key_from == "environment":
        monkeypatch.setenv("LANGSMITH_API_KEY", "the-key")
        ls_utils.get_env_var.cache_clear()
    httpx_mock.add_response(json={"sandboxes": []})

    with SandboxClient(api_endpoint=SANDBOX_API, api_key="the-key" if key_from == "argument" else None) as client:
        client.list_sandboxes()

    request = httpx_mock.get_requests()[0]
    assert _auth_of(request) == (None, "the-key")
    assert "x-tenant-id" not in request.headers


def test_profile_is_used_without_a_key(oauth_profile: Path, httpx_mock: HTTPXMock) -> None:
    httpx_mock.add_response(json={"sandboxes": []})

    # No endpoint either: it comes from the profile, as the main client's does.
    with SandboxClient() as client:
        client.list_sandboxes()

    request = httpx_mock.get_requests()[0]
    assert str(request.url) == f"{SANDBOX_API}/boxes"
    assert _auth_of(request) == ("Bearer token-0", None)
    assert request.headers["x-tenant-id"] == "workspace-1"


def test_profile_api_key_is_used_without_a_key(config_path: Path, httpx_mock: HTTPXMock) -> None:
    _write_profile(config_path, api_key="profile-key")
    httpx_mock.add_response(json={"sandboxes": []})

    with SandboxClient() as client:
        client.list_sandboxes()

    assert _auth_of(httpx_mock.get_requests()[0]) == (None, "profile-key")


def test_no_key_and_no_profile_sends_no_auth(config_path: Path, httpx_mock: HTTPXMock) -> None:
    httpx_mock.add_response(json={"sandboxes": []})

    with SandboxClient(api_endpoint=SANDBOX_API) as client:
        client.list_sandboxes()

    assert _auth_of(httpx_mock.get_requests()[0]) == (None, None)


def test_callers_own_auth_is_kept(oauth_profile: Path, httpx_mock: HTTPXMock) -> None:
    httpx_mock.add_response(json={"sandboxes": []})
    httpx_mock.add_response(json={"sandboxes": []})

    # Default headers that authenticate the client leave the profile unused.
    with SandboxClient(api_endpoint=SANDBOX_API, headers={"X-Service-Key": "svc"}) as client:
        client.list_sandboxes()
    # So does auth passed for one request.
    with SandboxClient(api_endpoint=SANDBOX_API) as client:
        client.list_sandboxes(headers={"Authorization": "Bearer mine"})

    service, per_request = httpx_mock.get_requests()
    assert _auth_of(service) == (None, None)
    assert service.headers["x-service-key"] == "svc"
    assert _auth_of(per_request) == ("Bearer mine", None)


# --- the profile's credentials stay on its own deployment --------------------------------


@pytest.mark.parametrize("pointed_by", ["argument", "environment"])
def test_profile_is_refused_for_another_endpoint(
    oauth_profile: Path,
    monkeypatch: pytest.MonkeyPatch,
    httpx_mock: HTTPXMock,
    caplog: pytest.LogCaptureFixture,
    pointed_by: str,
) -> None:
    if pointed_by == "environment":
        monkeypatch.setenv("LANGSMITH_ENDPOINT", "https://elsewhere.example.org")
        ls_utils.get_env_var.cache_clear()
    httpx_mock.add_response(json={"sandboxes": []})

    with caplog.at_level(logging.WARNING, logger="langsmith.sandbox._auth"):
        client = SandboxClient(
            api_endpoint="https://elsewhere.example.org/api/v2/sandboxes" if pointed_by == "argument" else None
        )
    with client:
        client.list_sandboxes()

    request = httpx_mock.get_requests()[0]
    assert request.url.host == "elsewhere.example.org"
    assert _auth_of(request) == (None, None)
    assert "x-tenant-id" not in request.headers
    assert "Not using the LangSmith client's credentials" in caplog.text
    assert "token-0" not in caplog.text


def test_profile_reaches_only_data_planes_its_control_plane_returned(
    oauth_profile: Path, httpx_mock: HTTPXMock
) -> None:
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes/box", json=BOX)
    httpx_mock.add_response(url=f"{DATAPLANE}/download?path=%2Ftmp%2Fa", content=b"a")
    httpx_mock.add_response(url="https://other.example.org/download?path=%2Ftmp%2Fa", content=b"a")

    with SandboxClient() as client:
        sandbox = client.get_sandbox("box")
        sandbox.read("/tmp/a")
        # A sandbox the control plane did not return, on a host of the caller's choosing.
        Sandbox(name="mine", dataplane_url="https://other.example.org", status="ready", _client=client).read("/tmp/a")

    _, returned, chosen = httpx_mock.get_requests()
    assert _auth_of(returned) == ("Bearer token-0", None)
    assert returned.headers["x-tenant-id"] == "workspace-1"
    assert _auth_of(chosen) == (None, None)
    assert "x-tenant-id" not in chosen.headers


# --- the token is read each time, never kept ------------------------------------------------


def test_http_requests_read_the_token_each_time(
    oauth_profile: Path, renewals: list[str], httpx_mock: HTTPXMock
) -> None:
    _write_profile(
        oauth_profile, oauth={"access_token": "token-0", "refresh_token": "refresh-0", "expires_at": _expiry(-5)}
    )
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes/box", json=BOX)
    httpx_mock.add_response(url=f"{DATAPLANE}/download?path=%2Ftmp%2Fa", content=b"a")

    with SandboxClient() as client:
        client.get_sandbox("box").read("/tmp/a")

    control, data = httpx_mock.get_requests()
    assert _auth_of(control) == ("Bearer token-1", None)
    assert _auth_of(data) == ("Bearer token-2", None)
    # Each renewal spent the refresh token the one before it stored.
    assert renewals == ["refresh-0", "refresh-1"]
    stored = json.loads(oauth_profile.read_text(encoding="utf-8"))["profiles"]["dev"]["oauth"]
    assert stored["refresh_token"] == "refresh-2"


def test_a_token_renewed_by_another_process_is_picked_up(
    oauth_profile: Path, renewals: list[str], httpx_mock: HTTPXMock
) -> None:
    _write_profile(
        oauth_profile, oauth={"access_token": "token-0", "refresh_token": "refresh-0", "expires_at": _expiry(30)}
    )
    httpx_mock.add_response(json={"sandboxes": []})

    with SandboxClient() as client:
        # The CLI renews the profile after the client read it.
        _write_profile(
            oauth_profile,
            oauth={"access_token": "from-cli", "refresh_token": "refresh-cli", "expires_at": _expiry(3600)},
        )
        client.list_sandboxes()

    assert _auth_of(httpx_mock.get_requests()[0]) == ("Bearer from-cli", None)
    assert renewals == []


def test_each_websocket_connect_reads_the_token(
    oauth_profile: Path, renewals: list[str], httpx_mock: HTTPXMock
) -> None:
    _write_profile(
        oauth_profile,
        workspace_id="workspace-1",
        oauth={"access_token": "token-0", "refresh_token": "refresh-0", "expires_at": _expiry(-5)},
    )
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes/box", json=BOX)

    with SandboxClient(headers={"X-Extra": "1"}) as client:
        sandbox = client.get_sandbox("box")
        with patch("langsmith.sandbox._ws_execute.run_ws_stream") as run_ws_stream:
            run_ws_stream.side_effect = ConnectionAbortedError("stop after the handshake")
            for _ in range(2):
                with pytest.raises(ConnectionAbortedError):
                    sandbox.run("true", wait=False)

    first, second = (call.kwargs["headers"] for call in run_ws_stream.call_args_list)
    assert all(call.args[1] is None for call in run_ws_stream.call_args_list)  # no API key
    assert first["Authorization"] == "Bearer token-2"  # token-1 went to get_sandbox
    assert second["Authorization"] == "Bearer token-3"
    assert first["X-Tenant-Id"] == "workspace-1"
    assert first["x-extra"] == "1"


def test_each_tunnel_connect_reads_the_token(oauth_profile: Path, renewals: list[str], httpx_mock: HTTPXMock) -> None:
    _write_profile(
        oauth_profile, oauth={"access_token": "token-0", "refresh_token": "refresh-0", "expires_at": _expiry(-5)}
    )
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes/box", json=BOX)
    connect = MagicMock()

    with SandboxClient() as client:
        sandbox = client.get_sandbox("box")
        with (
            patch("langsmith.sandbox._tunnel._ensure_websockets", return_value=connect),
            patch("langsmith.sandbox._yamux.YamuxSession"),
            patch.object(Tunnel, "_start"),
        ):
            tunnel = sandbox.tunnel(5432)
            tunnel._connect()
            tunnel._connect()  # a reconnect
            tunnel.close()

    sent = [call.kwargs["additional_headers"]["authorization"] for call in connect.call_args_list]
    assert sent == ["Bearer token-2", "Bearer token-3"]


# --- async and conversions ---------------------------------------------------------------------


async def test_async_client_uses_the_profile(oauth_profile: Path, renewals: list[str], httpx_mock: HTTPXMock) -> None:
    _write_profile(
        oauth_profile,
        workspace_id="workspace-1",
        oauth={"access_token": "token-0", "refresh_token": "refresh-0", "expires_at": _expiry(-5)},
    )
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes/box", json=BOX)
    httpx_mock.add_response(url=f"{DATAPLANE}/download?path=%2Ftmp%2Fa", content=b"a")

    async with AsyncSandboxClient() as client:
        sandbox = await client.get_sandbox("box")
        await sandbox.read("/tmp/a")
        with patch("langsmith.sandbox._ws_execute.run_ws_stream_async") as run_ws_stream:
            run_ws_stream.side_effect = ConnectionAbortedError("stop after the handshake")
            with pytest.raises(ConnectionAbortedError):
                await sandbox.run("true", wait=False)

    control, data = httpx_mock.get_requests()
    assert _auth_of(control) == ("Bearer token-1", None)
    assert _auth_of(data) == ("Bearer token-2", None)
    assert data.headers["x-tenant-id"] == "workspace-1"
    assert run_ws_stream.call_args.kwargs["headers"]["Authorization"] == "Bearer token-3"


async def test_async_client_keeps_a_key_over_the_profile(oauth_profile: Path, httpx_mock: HTTPXMock) -> None:
    httpx_mock.add_response(json={"sandboxes": []})

    async with AsyncSandboxClient(api_endpoint=SANDBOX_API, api_key="the-key") as client:
        await client.list_sandboxes()

    assert _auth_of(httpx_mock.get_requests()[0]) == (None, "the-key")


async def test_converted_clients_and_sandboxes_keep_the_profile(oauth_profile: Path, httpx_mock: HTTPXMock) -> None:
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes/box", json=BOX)
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes", json={"sandboxes": []}, is_reusable=True)
    httpx_mock.add_response(url=f"{DATAPLANE}/download?path=%2Ftmp%2Fa", content=b"a", is_reusable=True)

    async with AsyncSandboxClient() as client:
        sandbox = await client.get_sandbox("box")
        sync_client = client.to_sync()
        sync_client.list_sandboxes()
        # The converted sandbox still reaches the data plane its control plane returned.
        sync_sandbox = sandbox.to_sync()
        sync_sandbox.read("/tmp/a")
        back = sync_sandbox.to_async()
        assert isinstance(back, AsyncSandbox)
        await back.read("/tmp/a")
        await sync_client.to_async().list_sandboxes()
        sync_client.close()

    requests = httpx_mock.get_requests()
    assert len(requests) == 5
    assert [_auth_of(request) for request in requests] == [("Bearer token-0", None)] * 5


def test_registries_use_the_profile(oauth_profile: Path, httpx_mock: HTTPXMock) -> None:
    httpx_mock.add_response(
        method="POST",
        url=f"{SANDBOX_API}/registries",
        json={"id": "reg-1", "name": "internal", "url": "registry.example.com"},
    )

    with SandboxClient() as client:
        client.registries.create(name="internal", url="registry.example.com", username="me", password="secret")

    request = httpx_mock.get_requests()[0]
    assert _auth_of(request) == ("Bearer token-0", None)
    assert request.headers["x-tenant-id"] == "workspace-1"


# --- the wrapped langsmith.Client ---------------------------------------------------------------


def test_a_passed_client_supplies_endpoint_workspace_and_credentials(config_path: Path, httpx_mock: HTTPXMock) -> None:
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes", json={"sandboxes": []}, is_reusable=True)
    main = Client(api_url=PROFILE_API, api_key="first-key", workspace_id="workspace-1", auto_batch_tracing=False)

    with SandboxClient(client=main) as client:
        client.list_sandboxes()
        # The client's credentials are read for each request, not copied.
        main.api_key = "second-key"
        client.list_sandboxes()

    first, second = httpx_mock.get_requests()
    assert _auth_of(first) == (None, "first-key")
    assert _auth_of(second) == (None, "second-key")
    assert first.headers["x-tenant-id"] == "workspace-1"


def test_an_api_key_wins_over_a_passed_client(config_path: Path, httpx_mock: HTTPXMock) -> None:
    httpx_mock.add_response(json={"sandboxes": []})
    main = Client(api_url=PROFILE_API, api_key="client-key", workspace_id="workspace-1", auto_batch_tracing=False)

    with SandboxClient(client=main, api_key="the-key") as client:
        client.list_sandboxes()

    request = httpx_mock.get_requests()[0]
    assert str(request.url) == f"{SANDBOX_API}/boxes"
    assert _auth_of(request) == (None, "the-key")
    assert "x-tenant-id" not in request.headers


def test_a_passed_clients_credentials_stay_on_its_deployment(
    config_path: Path, httpx_mock: HTTPXMock, caplog: pytest.LogCaptureFixture
) -> None:
    httpx_mock.add_response(json={"sandboxes": []})
    main = Client(api_url=PROFILE_API, api_key="client-key", auto_batch_tracing=False)

    with caplog.at_level(logging.WARNING, logger="langsmith.sandbox._auth"):
        client = SandboxClient(client=main, api_endpoint="https://elsewhere.example.org/api/v2/sandboxes")
    with client:
        client.list_sandboxes()

    assert _auth_of(httpx_mock.get_requests()[0]) == (None, None)
    assert "client-key" not in caplog.text


def test_closing_leaves_a_passed_client_open(config_path: Path, httpx_mock: HTTPXMock) -> None:
    httpx_mock.add_response(json={"sandboxes": []}, is_reusable=True)
    main = Client(api_url=PROFILE_API, api_key="client-key", auto_batch_tracing=False)

    with SandboxClient(client=main) as first:
        first.list_sandboxes()
        first.registries  # a view of the passed client's API
    # The passed client still carries requests for another sandbox client.
    with SandboxClient(client=main) as second:
        second.list_sandboxes()

    assert len(httpx_mock.get_requests()) == 2


def test_closing_one_converted_client_leaves_the_other_working(oauth_profile: Path, httpx_mock: HTTPXMock) -> None:
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes", json={"sandboxes": []}, is_reusable=True)

    client = SandboxClient()
    client.registries
    converted = client.to_async().to_sync()
    client.close()
    converted.list_sandboxes()
    converted.boxes.list()
    converted.close()

    assert len(httpx_mock.get_requests()) == 2
    assert [_auth_of(req) for req in httpx_mock.get_requests()] == [("Bearer token-0", None)] * 2


@pytest.mark.parametrize("status, attempts", [(503, 3), (500, 1)])
def test_requests_keep_the_sandbox_retry_policy(
    oauth_profile: Path, httpx_mock: HTTPXMock, status: int, attempts: int
) -> None:
    """Sandbox requests retry 502/503/504 and 429 only, whatever the wrapped client would retry."""
    httpx_mock.add_response(status_code=status, json={"detail": "no"}, is_reusable=True)

    with patch("time.sleep"), SandboxClient(max_retries=attempts - 1 if status == 503 else 3) as client:
        with pytest.raises(Exception):  # noqa: B017 - only the number of attempts matters here
            client.list_sandboxes()

    assert len(httpx_mock.get_requests()) == attempts


async def test_async_client_takes_a_passed_client(config_path: Path, httpx_mock: HTTPXMock) -> None:
    httpx_mock.add_response(url=f"{SANDBOX_API}/boxes", json={"sandboxes": []}, is_reusable=True)
    main = Client(api_url=PROFILE_API, api_key="client-key", workspace_id="workspace-1", auto_batch_tracing=False)

    async with AsyncSandboxClient(client=main) as client:
        await client.list_sandboxes()
    async with AsyncSandboxClient(client=main) as client:
        await client.list_sandboxes()

    requests = httpx_mock.get_requests()
    assert [_auth_of(request) for request in requests] == [(None, "client-key")] * 2
    assert requests[0].headers["x-tenant-id"] == "workspace-1"
