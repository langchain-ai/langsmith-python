"""Regression tests for total limits on async dataset and example listings."""

from unittest.mock import patch
from uuid import UUID

import pytest

from langsmith import AsyncClient
from langsmith._httpx import httpx


@pytest.mark.asyncio
@pytest.mark.parametrize("kind", ["datasets", "examples"])
@pytest.mark.parametrize(
    ("limit_args", "offset", "count", "requests"),
    [
        ({"limit": 0}, 0, 0, []),
        ({"limit": 1}, 1, 1, [(1, 1)]),
        ({"limit": 100}, 0, 100, [(0, 100)]),
        ({"limit": 150}, 1, 150, [(1, 100), (101, 50)]),
        ({}, 1, 204, [(1, 100), (101, 100), (201, 100)]),
        ({"limit": None}, 1, 204, [(1, 100), (101, 100), (201, 100)]),
    ],
)
async def test_list_total_limit(kind, limit_args, offset, count, requests):
    calls = []
    rows = [
        {
            "id": str(UUID(int=i)),
            "name": str(i),
            "created_at": "2026-01-01T00:00:00Z",
            "inputs": {"i": i},
            "dataset_id": str(UUID(int=999)),
        }
        for i in range(1, 206)
    ]

    def fetch(method, path, params):
        assert method == "GET"
        assert path == f"/{kind}"
        calls.append((params["offset"], params["limit"]))
        if kind == "examples":
            assert params["select"] == ["inputs"]
            assert params["exclude_default_fields"] is True
        return httpx.Response(200, json=rows[params["offset"] : params["offset"] + params["limit"]])

    async with AsyncClient(api_url="http://localhost:1984", api_key="test") as client:
        kwargs = {"offset": offset, **limit_args}
        if kind == "examples":
            kwargs.update(select=["inputs"], exclude_default_fields=True)
        with patch.object(AsyncClient, "_arequest_with_retries", side_effect=fetch):
            result = [row async for row in getattr(client, f"list_{kind}")(**kwargs)]

    assert [row.id for row in result] == [UUID(int=i) for i in range(offset + 1, offset + count + 1)]
    assert calls == requests


@pytest.mark.asyncio
@pytest.mark.parametrize("kind", ["datasets", "examples"])
async def test_list_early_cancellation(kind):
    row = {
        "id": str(UUID(int=1)),
        "name": "one",
        "created_at": "2026-01-01T00:00:00Z",
        "inputs": {},
        "dataset_id": str(UUID(int=999)),
    }
    async with AsyncClient(api_url="http://localhost:1984", api_key="test") as client:
        with patch.object(
            AsyncClient, "_arequest_with_retries", return_value=httpx.Response(200, json=[row] * 100)
        ) as req:
            iterator = getattr(client, f"list_{kind}")(limit=150)
            await anext(iterator)
            await iterator.aclose()
            assert req.await_count == 1


@pytest.mark.asyncio
async def test_zero_limit_does_not_resolve_dataset_name():
    async with AsyncClient(api_url="http://localhost:1984", api_key="test") as client:
        with patch.object(AsyncClient, "_arequest_with_retries") as req:
            assert [row async for row in client.list_examples(dataset_name="test", limit=0)] == []
            req.assert_not_awaited()
