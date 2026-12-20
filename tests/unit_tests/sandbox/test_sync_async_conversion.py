"""Tests for Sandbox <-> AsyncSandbox conversion."""

import dataclasses
from unittest.mock import patch

import pytest

from langsmith import Client, schemas
from langsmith._httpx import httpx
from langsmith.sandbox import (
    AsyncSandbox,
    AsyncSandboxClient,
    AsyncSandboxes,
    RunConfig,
    Sandbox,
    SandboxClient,
    Sandboxes,
)

SANDBOX_DATA = {
    "name": "test-sandbox",
    "dataplane_url": "https://sandbox-router.example.com/sb-123",
    "id": "11111111-2222-3333-4444-555555555555",
    "status": "ready",
    "status_message": None,
    "created_at": "2026-03-24T12:00:00Z",
    "updated_at": "2026-03-24T12:05:00Z",
    "idle_ttl_seconds": 600,
    "delete_after_stop_seconds": 86400,
    "stopped_at": None,
    "snapshot_id": "66666666-7777-8888-9999-000000000000",
    "vcpus": 2,
    "mem_bytes": 1024**3,
    "fs_capacity_bytes": 10 * 1024**3,
    "run_config": RunConfig(user="app", work_dir="/workspace", env_vars={"A": "1"}),
    "access_delegation": {"mode": "EXPLICIT", "permissions": ["datasets:read"]},
    "preserve_memory_on_stop": True,
    "labels": {"team": "agents"},
    "architecture": "arm64",
}

DATA_FIELDS = list(SANDBOX_DATA)


@pytest.fixture
def sync_client():
    return SandboxClient(
        api_endpoint="http://test-server:8080",
        api_key="test-key",
        timeout=42.0,
        max_retries=7,
        headers={"X-Service-Key": "svc"},
    )


@pytest.fixture
def async_client():
    return AsyncSandboxClient(
        api_endpoint="http://test-server:8080",
        api_key="test-key",
        timeout=42.0,
        max_retries=7,
        headers={"X-Service-Key": "svc"},
    )


class TestClientConversion:
    def test_to_async_copies_config(self, sync_client):
        converted = sync_client.to_async()
        assert isinstance(converted, AsyncSandboxClient)
        assert converted._base_url == sync_client._base_url
        assert converted._api_key == sync_client._api_key
        assert converted._timeout == sync_client._timeout
        assert converted._max_retries == sync_client._max_retries
        assert converted._default_headers == sync_client._default_headers

    def test_to_sync_copies_config(self, async_client):
        converted = async_client.to_sync()
        assert isinstance(converted, SandboxClient)
        assert converted._base_url == async_client._base_url
        assert converted._api_key == async_client._api_key
        assert converted._timeout == async_client._timeout
        assert converted._max_retries == async_client._max_retries
        assert converted._default_headers == async_client._default_headers

    def test_roundtrip(self, sync_client):
        roundtripped = sync_client.to_async().to_sync()
        assert roundtripped._base_url == sync_client._base_url
        assert roundtripped._api_key == sync_client._api_key
        assert roundtripped._default_headers == sync_client._default_headers

    def test_to_async_without_optional_config(self):
        client = SandboxClient(api_endpoint="http://test-server:8080")
        converted = client.to_async()
        assert converted._api_key == client._api_key
        assert converted._default_headers == {}


class TestSandboxConversion:
    def test_to_async_copies_fields(self, sync_client):
        sb = Sandbox.from_dict(SANDBOX_DATA, client=sync_client, auto_delete=True)
        converted = sb.to_async()
        assert isinstance(converted, AsyncSandbox)
        for field in DATA_FIELDS:
            assert getattr(converted, field) == getattr(sb, field), field
        assert isinstance(converted._client, AsyncSandboxClient)
        assert converted._client._base_url == sync_client._base_url

    def test_to_sync_copies_fields(self, async_client):
        sb = AsyncSandbox.from_dict(SANDBOX_DATA, client=async_client, auto_delete=True)
        converted = sb.to_sync()
        assert isinstance(converted, Sandbox)
        for field in DATA_FIELDS:
            assert getattr(converted, field) == getattr(sb, field), field
        assert isinstance(converted._client, SandboxClient)
        assert converted._client._base_url == async_client._base_url

    def test_conversion_disables_auto_delete(self, sync_client, async_client):
        sb = Sandbox.from_dict(SANDBOX_DATA, client=sync_client, auto_delete=True)
        assert sb.to_async()._auto_delete is False
        asb = AsyncSandbox.from_dict(SANDBOX_DATA, client=async_client, auto_delete=True)
        assert asb.to_sync()._auto_delete is False

    @pytest.mark.parametrize("context_manager", [True, False])
    async def test_to_async_closes_its_request_pool(self, httpx_mock, context_manager):
        httpx_mock.add_response(
            method="GET", url=f"{SANDBOX_DATA['dataplane_url']}/download?path=file", content=b"data", is_reusable=True
        )
        with Sandboxes(api_endpoint="https://control.example.com/api/v2/sandboxes", api_key="test-key") as client:
            sb = Sandbox.from_dict(SANDBOX_DATA, client=client, auto_delete=True)
            owned = sb.to_async()
            async with sb.to_async() as sibling:
                pool = owned._client._get_api()._client
                sibling_pool = sibling._client._get_api()._client
                transport = pool._transport_for_url(httpx.URL(SANDBOX_DATA["dataplane_url"]))
                try:
                    assert await sibling.read("file") == b"data"
                    with patch.object(transport, "handle_async_request", wraps=transport.handle_async_request) as send:
                        if context_manager:
                            async with owned:
                                assert await owned.read("file") == b"data"
                        else:
                            assert await owned.read("file") == b"data"
                            await owned.aclose()
                        send.assert_awaited_once()
                    assert pool.is_closed
                    assert not sibling_pool.is_closed
                    assert await sibling.read("file") == b"data"
                    assert sb.read("file") == b"data"
                finally:
                    await owned.aclose()
            assert sibling_pool.is_closed

    async def test_to_async_leaves_caller_pool_open(self, httpx_mock):
        httpx_mock.add_response(
            method="GET", url=f"{SANDBOX_DATA['dataplane_url']}/download?path=file", content=b"data", is_reusable=True
        )
        main = Client(
            api_url="https://control.example.com",
            api_key="test-key",
            auto_batch_tracing=False,
            info=schemas.LangSmithInfo(),
        )
        try:
            async with main.sandboxes as borrowed_client:
                pool = borrowed_client._get_api()._client
                with Sandboxes(client=main, api_key="test-key") as sync:
                    sb = Sandbox.from_dict(SANDBOX_DATA, client=sync, auto_delete=True)
                    async with sb.to_async() as implicit:
                        assert implicit._client._get_api()._client is pool
                        assert await implicit.read("file") == b"data"
                    async with sb.to_async(client=borrowed_client):
                        pass
                    assert not borrowed_client._http.is_closed
                    assert not pool.is_closed
                    assert await sb.to_async(client=borrowed_client).read("file") == b"data"
        finally:
            await main._get_langsmith_api().close()
            main.close(timeout=0)

    @pytest.mark.parametrize("context_manager", [True, False])
    async def test_to_sync_closes_its_request_pool(self, httpx_mock, context_manager):
        httpx_mock.add_response(
            method="GET", url=f"{SANDBOX_DATA['dataplane_url']}/download?path=file", content=b"data", is_reusable=True
        )
        async with AsyncSandboxes(
            api_endpoint="https://control.example.com/api/v2/sandboxes", api_key="test-key"
        ) as client:
            asb = AsyncSandbox.from_dict(SANDBOX_DATA, client=client, auto_delete=True)
            owned = asb.to_sync()
            with asb.to_sync() as sibling:
                pool = owned._client._get_api()._client
                sibling_pool = sibling._client._get_api()._client
                transport = pool._transport_for_url(httpx.URL(SANDBOX_DATA["dataplane_url"]))
                try:
                    assert sibling.read("file") == b"data"
                    with patch.object(transport, "handle_request", wraps=transport.handle_request) as send:
                        if context_manager:
                            with owned:
                                assert owned.read("file") == b"data"
                        else:
                            assert owned.read("file") == b"data"
                            owned.close()
                        send.assert_called_once()
                    assert owned._client._http.is_closed
                    assert pool.is_closed
                    assert not sibling_pool.is_closed
                    assert sibling.read("file") == b"data"
                    assert await asb.read("file") == b"data"
                finally:
                    owned.close()
            assert sibling_pool.is_closed

    async def test_to_sync_leaves_caller_pool_open(self, httpx_mock):
        httpx_mock.add_response(
            method="GET", url=f"{SANDBOX_DATA['dataplane_url']}/download?path=file", content=b"data", is_reusable=True
        )
        main = Client(
            api_url="https://control.example.com",
            api_key="test-key",
            auto_batch_tracing=False,
            info=schemas.LangSmithInfo(),
        )
        try:
            with Sandboxes(client=main, api_key="test-key") as borrowed_client:
                pool = borrowed_client._get_api()._client
                async with main.sandboxes as async_client:
                    asb = AsyncSandbox.from_dict(SANDBOX_DATA, client=async_client, auto_delete=True)
                    with asb.to_sync() as implicit:
                        assert implicit._client._get_api()._client is pool
                        assert implicit.read("file") == b"data"
                    with asb.to_sync(client=borrowed_client):
                        pass
                    assert not borrowed_client._http.is_closed
                    assert not pool.is_closed
                    assert asb.to_sync(client=borrowed_client).read("file") == b"data"
        finally:
            await main._get_langsmith_api().close()
            main.close(timeout=0)

    async def test_round_tripped_to_sync_survives_source_close_and_closes_own_pool(self, httpx_mock):
        httpx_mock.add_response(
            method="GET",
            url="https://control.example.com/api/v2/sandboxes/boxes",
            json={"sandboxes": []},
            is_reusable=True,
        )
        source = Sandboxes(api_endpoint="https://control.example.com/api/v2/sandboxes", api_key="test-key")
        source_pool = source._get_api()._client
        as_async = source.to_async()
        converted = as_async.to_sync()
        converted_pool = converted._get_api()._client
        assert converted_pool is not source_pool
        source.close()
        assert source_pool.is_closed
        assert not converted_pool.is_closed
        try:
            assert converted.list_sandboxes() == []
            assert converted.boxes.list().sandboxes == []
        finally:
            converted.close()
            await as_async.aclose()
        assert converted_pool.is_closed

    async def test_async_to_sync_survives_standalone_aclose(self, httpx_mock):
        httpx_mock.add_response(
            method="GET",
            url="https://control.example.com/api/v2/sandboxes/boxes",
            json={"sandboxes": []},
            is_reusable=True,
        )
        source = AsyncSandboxes(api_endpoint="https://control.example.com/api/v2/sandboxes", api_key="test-key")
        converted = source.to_sync()
        converted_pool = converted._get_api()._client
        await source.aclose()
        assert not converted_pool.is_closed
        try:
            assert converted.list_sandboxes() == []
            assert converted.boxes.list().sandboxes == []
        finally:
            converted.close()
        assert converted_pool.is_closed

    async def test_round_tripped_to_sync_leaves_caller_client_open(self, httpx_mock):
        httpx_mock.add_response(
            method="GET",
            url="https://control.example.com/api/v2/sandboxes/boxes",
            json={"sandboxes": []},
            is_reusable=True,
        )
        main = Client(
            api_url="https://control.example.com",
            api_key="test-key",
            auto_batch_tracing=False,
            info=schemas.LangSmithInfo(),
        )
        try:
            main_pool = main._get_langsmith_api_sync()._client
            with Sandboxes(client=main, api_key="test-key") as sync:
                async with sync.to_async() as as_async:
                    with as_async.to_sync() as converted:
                        assert converted._get_api()._client is main_pool
                        assert converted.boxes.list().sandboxes == []
            assert not main_pool.is_closed
            with Sandboxes(client=main, api_key="test-key") as after:
                assert after.boxes.list().sandboxes == []
        finally:
            await main._get_langsmith_api().close()
            main.close(timeout=0)

    def test_explicit_client_is_used(self, sync_client, async_client):
        sb = Sandbox.from_dict(SANDBOX_DATA, client=sync_client, auto_delete=False)
        assert sb.to_async(client=async_client)._client is async_client
        asb = AsyncSandbox.from_dict(SANDBOX_DATA, client=async_client, auto_delete=False)
        assert asb.to_sync(client=sync_client)._client is sync_client

    def test_data_fields_stay_in_sync(self):
        """Conversion copies every non-internal dataclass field.

        Guards against a new field being added to one class but missed in
        the conversion methods.
        """
        sync_fields = {f.name for f in dataclasses.fields(Sandbox)}
        async_fields = {f.name for f in dataclasses.fields(AsyncSandbox)}
        assert {f for f in sync_fields if not f.startswith("_")} == set(DATA_FIELDS)
        assert {f for f in async_fields if not f.startswith("_")} == set(DATA_FIELDS)
