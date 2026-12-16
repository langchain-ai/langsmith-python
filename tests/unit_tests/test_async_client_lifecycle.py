"""The handwritten async client owns both legacy and v2 HTTP transports."""

import pytest

from langsmith.async_client import AsyncClient


@pytest.mark.asyncio
async def test_aclose_releases_both_http_clients() -> None:
    client = AsyncClient(api_url="http://localhost:1984", api_key="test", disable_prompt_cache=True)
    generated = client._langsmith_api
    try:
        assert not client._client.is_closed
        assert not generated.is_closed()

        await client.aclose()

        assert client._client.is_closed
        assert generated.is_closed()
        # Closing an already closed owner should remain safe.
        await client.aclose()
    finally:
        await generated.close()
        await client.aclose()


@pytest.mark.asyncio
async def test_generated_client_closes_when_legacy_close_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    class CloseError(Exception):
        pass

    client = AsyncClient(api_url="http://localhost:1984", api_key="test", disable_prompt_cache=True)
    generated = client._langsmith_api
    original_close = client._client.aclose

    async def fail_close() -> None:
        raise CloseError("synthetic legacy close failure")

    try:
        monkeypatch.setattr(client._client, "aclose", fail_close)
        with pytest.raises(CloseError, match="synthetic legacy close failure"):
            await client.aclose()
        assert generated.is_closed()
    finally:
        await generated.close()
        await original_close()


@pytest.mark.asyncio
@pytest.mark.parametrize("raise_in_context", [False, True])
async def test_async_context_releases_both_http_clients(raise_in_context: bool) -> None:
    class BodyError(Exception):
        pass

    client = AsyncClient(api_url="http://localhost:1984", api_key="test", disable_prompt_cache=True)
    generated = client._langsmith_api
    try:
        try:
            async with client:
                if raise_in_context:
                    raise BodyError("synthetic body failure")
        except BodyError:
            assert raise_in_context
        else:
            assert not raise_in_context

        assert client._client.is_closed
        assert generated.is_closed()
    finally:
        await generated.close()
        await client.aclose()
