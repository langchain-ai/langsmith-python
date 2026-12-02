# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from langsmith import Langsmith, AsyncLangsmith
from tests.utils import assert_matches_type
from langsmith._utils import parse_datetime
from langsmith.types.sandboxes import (
    CommandHistory,
    CommandHistoryQueryResponse,
    CommandHistoryRetrieveOutputResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestCommandHistory:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Langsmith) -> None:
        command_history = client.sandboxes.command_history.retrieve(
            command_id="command_id",
            sandbox_id="sandbox_id",
        )
        assert_matches_type(CommandHistory, command_history, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Langsmith) -> None:

        response = client.sandboxes.command_history.with_raw_response.retrieve(
            command_id="command_id",
            sandbox_id="sandbox_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        command_history = response.parse()
        assert_matches_type(CommandHistory, command_history, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Langsmith) -> None:
        with client.sandboxes.command_history.with_streaming_response.retrieve(
            command_id="command_id",
            sandbox_id="sandbox_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            command_history = response.parse()
            assert_matches_type(CommandHistory, command_history, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            client.sandboxes.command_history.with_raw_response.retrieve(
                command_id="command_id",
                sandbox_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `command_id` but received ''"):
            client.sandboxes.command_history.with_raw_response.retrieve(
                command_id="",
                sandbox_id="sandbox_id",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_query(self, client: Langsmith) -> None:
        command_history = client.sandboxes.command_history.query(
            sandbox_id="sandbox_id",
        )
        assert_matches_type(CommandHistoryQueryResponse, command_history, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_query_with_all_params(self, client: Langsmith) -> None:
        command_history = client.sandboxes.command_history.query(
            sandbox_id="sandbox_id",
            cursor="cursor",
            filters={
                "search_contains": "search_contains",
                "started_after": parse_datetime("2019-12-27T18:11:19.117Z"),
                "started_before": parse_datetime("2019-12-27T18:11:19.117Z"),
                "status": ["RUNNING"],
                "transport": ["HTTP"],
            },
            page_size=0,
            since="since",
        )
        assert_matches_type(CommandHistoryQueryResponse, command_history, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_query(self, client: Langsmith) -> None:

        response = client.sandboxes.command_history.with_raw_response.query(
            sandbox_id="sandbox_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        command_history = response.parse()
        assert_matches_type(CommandHistoryQueryResponse, command_history, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_query(self, client: Langsmith) -> None:
        with client.sandboxes.command_history.with_streaming_response.query(
            sandbox_id="sandbox_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            command_history = response.parse()
            assert_matches_type(CommandHistoryQueryResponse, command_history, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_query(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            client.sandboxes.command_history.with_raw_response.query(
                sandbox_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_output(self, client: Langsmith) -> None:
        command_history = client.sandboxes.command_history.retrieve_output(
            command_id="command_id",
            sandbox_id="sandbox_id",
        )
        assert_matches_type(CommandHistoryRetrieveOutputResponse, command_history, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_output_with_all_params(self, client: Langsmith) -> None:
        command_history = client.sandboxes.command_history.retrieve_output(
            command_id="command_id",
            sandbox_id="sandbox_id",
            cursor="cursor",
            max_bytes_per_stream=0,
            max_events_per_stream=0,
        )
        assert_matches_type(CommandHistoryRetrieveOutputResponse, command_history, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_output(self, client: Langsmith) -> None:

        response = client.sandboxes.command_history.with_raw_response.retrieve_output(
            command_id="command_id",
            sandbox_id="sandbox_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        command_history = response.parse()
        assert_matches_type(CommandHistoryRetrieveOutputResponse, command_history, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_output(self, client: Langsmith) -> None:
        with client.sandboxes.command_history.with_streaming_response.retrieve_output(
            command_id="command_id",
            sandbox_id="sandbox_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            command_history = response.parse()
            assert_matches_type(CommandHistoryRetrieveOutputResponse, command_history, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve_output(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            client.sandboxes.command_history.with_raw_response.retrieve_output(
                command_id="command_id",
                sandbox_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `command_id` but received ''"):
            client.sandboxes.command_history.with_raw_response.retrieve_output(
                command_id="",
                sandbox_id="sandbox_id",
            )


class TestAsyncCommandHistory:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncLangsmith) -> None:
        command_history = await async_client.sandboxes.command_history.retrieve(
            command_id="command_id",
            sandbox_id="sandbox_id",
        )
        assert_matches_type(CommandHistory, command_history, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.sandboxes.command_history.with_raw_response.retrieve(
            command_id="command_id",
            sandbox_id="sandbox_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        command_history = await response.parse()
        assert_matches_type(CommandHistory, command_history, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncLangsmith) -> None:
        async with async_client.sandboxes.command_history.with_streaming_response.retrieve(
            command_id="command_id",
            sandbox_id="sandbox_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            command_history = await response.parse()
            assert_matches_type(CommandHistory, command_history, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            await async_client.sandboxes.command_history.with_raw_response.retrieve(
                command_id="command_id",
                sandbox_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `command_id` but received ''"):
            await async_client.sandboxes.command_history.with_raw_response.retrieve(
                command_id="",
                sandbox_id="sandbox_id",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_query(self, async_client: AsyncLangsmith) -> None:
        command_history = await async_client.sandboxes.command_history.query(
            sandbox_id="sandbox_id",
        )
        assert_matches_type(CommandHistoryQueryResponse, command_history, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_query_with_all_params(self, async_client: AsyncLangsmith) -> None:
        command_history = await async_client.sandboxes.command_history.query(
            sandbox_id="sandbox_id",
            cursor="cursor",
            filters={
                "search_contains": "search_contains",
                "started_after": parse_datetime("2019-12-27T18:11:19.117Z"),
                "started_before": parse_datetime("2019-12-27T18:11:19.117Z"),
                "status": ["RUNNING"],
                "transport": ["HTTP"],
            },
            page_size=0,
            since="since",
        )
        assert_matches_type(CommandHistoryQueryResponse, command_history, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_query(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.sandboxes.command_history.with_raw_response.query(
            sandbox_id="sandbox_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        command_history = await response.parse()
        assert_matches_type(CommandHistoryQueryResponse, command_history, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_query(self, async_client: AsyncLangsmith) -> None:
        async with async_client.sandboxes.command_history.with_streaming_response.query(
            sandbox_id="sandbox_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            command_history = await response.parse()
            assert_matches_type(CommandHistoryQueryResponse, command_history, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_query(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            await async_client.sandboxes.command_history.with_raw_response.query(
                sandbox_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_output(self, async_client: AsyncLangsmith) -> None:
        command_history = await async_client.sandboxes.command_history.retrieve_output(
            command_id="command_id",
            sandbox_id="sandbox_id",
        )
        assert_matches_type(CommandHistoryRetrieveOutputResponse, command_history, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_output_with_all_params(self, async_client: AsyncLangsmith) -> None:
        command_history = await async_client.sandboxes.command_history.retrieve_output(
            command_id="command_id",
            sandbox_id="sandbox_id",
            cursor="cursor",
            max_bytes_per_stream=0,
            max_events_per_stream=0,
        )
        assert_matches_type(CommandHistoryRetrieveOutputResponse, command_history, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_output(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.sandboxes.command_history.with_raw_response.retrieve_output(
            command_id="command_id",
            sandbox_id="sandbox_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        command_history = await response.parse()
        assert_matches_type(CommandHistoryRetrieveOutputResponse, command_history, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_output(self, async_client: AsyncLangsmith) -> None:
        async with async_client.sandboxes.command_history.with_streaming_response.retrieve_output(
            command_id="command_id",
            sandbox_id="sandbox_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            command_history = await response.parse()
            assert_matches_type(CommandHistoryRetrieveOutputResponse, command_history, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve_output(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            await async_client.sandboxes.command_history.with_raw_response.retrieve_output(
                command_id="command_id",
                sandbox_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `command_id` but received ''"):
            await async_client.sandboxes.command_history.with_raw_response.retrieve_output(
                command_id="",
                sandbox_id="sandbox_id",
            )
