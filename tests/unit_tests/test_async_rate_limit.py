"""Offline checks for async request retry behavior."""

import asyncio
from unittest.mock import AsyncMock, call, patch

import pytest
from freezegun import freeze_time

from langsmith import AsyncClient
from langsmith import utils as ls_utils
from langsmith._httpx import httpx


def response(status: int, retry_after: str | None = None) -> httpx.Response:
    headers = {"Retry-After": retry_after} if retry_after is not None else {}
    return httpx.Response(
        status, headers=headers, json=[], request=httpx.Request("GET", "http://localhost:1984/datasets")
    )


@pytest.mark.asyncio
async def test_list_datasets_recovers_from_rate_limit() -> None:
    async with AsyncClient(api_url="http://localhost:1984", api_key="offline") as client:
        with (
            patch.object(client._client, "request", side_effect=[response(429, "2"), response(200)]) as send,
            patch("langsmith.async_client.asyncio.sleep", new_callable=AsyncMock) as sleep,
            patch("langsmith.async_client.random.random", return_value=0.5),
        ):
            assert [row async for row in client.list_datasets()] == []
            assert send.await_count == 2
            sleep.assert_awaited_once_with(2.5)


@pytest.mark.asyncio
async def test_rate_limit_exhaustion() -> None:
    async with AsyncClient(api_url="http://localhost:1984", api_key="offline") as client:
        with (
            patch.object(client._client, "request", side_effect=[response(429, "2") for _ in range(3)]) as send,
            patch("langsmith.async_client.asyncio.sleep", new_callable=AsyncMock) as sleep,
            patch("langsmith.async_client.random.random", return_value=0.5),
        ):
            with pytest.raises(ls_utils.LangSmithRateLimitError) as exc:
                await client._arequest_with_retries("GET", "/datasets", stop_after_attempt=3)
            assert isinstance(exc.value.__cause__, httpx.HTTPStatusError)
            assert send.await_count == 3
            assert sleep.await_args_list == [call(2.5), call(4.5)]


@pytest.mark.asyncio
@pytest.mark.parametrize("header", [None, "bad", "NaN", "inf", "-1"])
async def test_invalid_retry_after_falls_back(header: str | None) -> None:
    async with AsyncClient(api_url="http://localhost:1984", api_key="offline") as client:
        with (
            patch.object(client._client, "request", side_effect=[response(429, header), response(200)]),
            patch("langsmith.async_client.asyncio.sleep", new_callable=AsyncMock) as sleep,
            patch("langsmith.async_client.random.random", return_value=0.5),
        ):
            await client._arequest_with_retries("HEAD", "/datasets")
            sleep.assert_awaited_once_with(30.5)


@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("header", "delay"),
    [("Thu, 01 Jan 2026 00:01:00 GMT", 60.5), ("Wed, 31 Dec 2025 23:59:00 GMT", 0.5)],
)
@freeze_time("2026-01-01 00:00:00")
async def test_retry_after_http_date(header: str, delay: float) -> None:
    async with AsyncClient(api_url="http://localhost:1984", api_key="offline") as client:
        with (
            patch.object(client._client, "request", side_effect=[response(429, header), response(200)]),
            patch("langsmith.async_client.asyncio.sleep", new_callable=AsyncMock) as sleep,
            patch("langsmith.async_client.random.random", return_value=0.5),
        ):
            await client._arequest_with_retries("GET", "/datasets")
            sleep.assert_awaited_once_with(delay)


@pytest.mark.asyncio
async def test_cancellation_during_rate_limit_wait() -> None:
    async with AsyncClient(api_url="http://localhost:1984", api_key="offline") as client:
        with (
            patch.object(client._client, "request", return_value=response(429, "2")) as send,
            patch("langsmith.async_client.asyncio.sleep", new_callable=AsyncMock, side_effect=asyncio.CancelledError),
        ):
            with pytest.raises(asyncio.CancelledError):
                await client._arequest_with_retries("GET", "/datasets")
            assert send.await_count == 1


@pytest.mark.asyncio
@pytest.mark.parametrize("method", ["POST", "PATCH", "PUT", "DELETE"])
async def test_writes_do_not_retry_rate_limit(method: str) -> None:
    async with AsyncClient(api_url="http://localhost:1984", api_key="offline") as client:
        with (
            patch.object(client._client, "request", return_value=response(429, "2")) as send,
            patch("langsmith.async_client.asyncio.sleep", new_callable=AsyncMock) as sleep,
        ):
            with pytest.raises(ls_utils.LangSmithRateLimitError):
                await client._arequest_with_retries(method, "/datasets")
            assert send.await_count == 1
            sleep.assert_not_awaited()


@pytest.mark.asyncio
async def test_explicit_write_rate_limit_retry_is_preserved() -> None:
    async with AsyncClient(api_url="http://localhost:1984", api_key="offline") as client:
        with (
            patch.object(client._client, "request", side_effect=[response(429, "2"), response(200)]) as send,
            patch("langsmith.async_client.asyncio.sleep", new_callable=AsyncMock) as sleep,
            patch("langsmith.async_client.random.random", return_value=0.5),
        ):
            await client._arequest_with_retries("POST", "/datasets", retry_on=(ls_utils.LangSmithRateLimitError,))
            assert send.await_count == 2
            sleep.assert_awaited_once_with(1.25)


@pytest.mark.asyncio
@pytest.mark.parametrize("status", [401, 502])
async def test_other_http_statuses_keep_existing_behavior(status: int) -> None:
    async with AsyncClient(api_url="http://localhost:1984", api_key="offline") as client:
        with (
            patch.object(client._client, "request", side_effect=[response(status), response(200)]) as send,
            patch("langsmith.async_client.asyncio.sleep", new_callable=AsyncMock) as sleep,
            patch("langsmith.async_client.random.random", return_value=0.5),
        ):
            if status == 401:
                with pytest.raises(ls_utils.LangSmithAuthError):
                    await client._arequest_with_retries("GET", "/datasets")
                assert send.await_count == 1
                sleep.assert_not_awaited()
            else:
                assert (await client._arequest_with_retries("GET", "/datasets")).status_code == 200
                assert send.await_count == 2
                sleep.assert_awaited_once_with(1.25)
