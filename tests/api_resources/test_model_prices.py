# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from langsmith import Langsmith, AsyncLangsmith
from tests.utils import assert_matches_type
from langsmith.types import ModelPrice
from langsmith._utils import parse_datetime
from langsmith.pagination import SyncItemsCursorGetPagination, AsyncItemsCursorGetPagination

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestModelPrices:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Langsmith) -> None:
        model_price = client.model_prices.create(
            completion_cost="0.000008",
            name="gpt-4o (negotiated rate)",
            prompt_cost="0.000002",
        )
        assert_matches_type(ModelPrice, model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Langsmith) -> None:
        model_price = client.model_prices.create(
            completion_cost="0.000008",
            name="gpt-4o (negotiated rate)",
            prompt_cost="0.000002",
            completion_cost_details={"foo": 0},
            match_path=["string"],
            match_pattern="^gpt-4o$",
            model_config_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            prompt_cost_details={"cache_read": "0.000001"},
            prompt_tokens_above=0,
            provider="openai",
            start_time=parse_datetime("2019-12-27T18:11:19.117Z"),
        )
        assert_matches_type(ModelPrice, model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Langsmith) -> None:

        response = client.model_prices.with_raw_response.create(
            completion_cost="0.000008",
            name="gpt-4o (negotiated rate)",
            prompt_cost="0.000002",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_price = response.parse()
        assert_matches_type(ModelPrice, model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Langsmith) -> None:
        with client.model_prices.with_streaming_response.create(
            completion_cost="0.000008",
            name="gpt-4o (negotiated rate)",
            prompt_cost="0.000002",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_price = response.parse()
            assert_matches_type(ModelPrice, model_price, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Langsmith) -> None:
        model_price = client.model_prices.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(ModelPrice, model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Langsmith) -> None:

        response = client.model_prices.with_raw_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_price = response.parse()
        assert_matches_type(ModelPrice, model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Langsmith) -> None:
        with client.model_prices.with_streaming_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_price = response.parse()
            assert_matches_type(ModelPrice, model_price, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.model_prices.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Langsmith) -> None:
        model_price = client.model_prices.update(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            completion_cost="0.000008",
            name="gpt-4o (negotiated rate)",
            prompt_cost="0.000002",
        )
        assert_matches_type(ModelPrice, model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Langsmith) -> None:
        model_price = client.model_prices.update(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            completion_cost="0.000008",
            name="gpt-4o (negotiated rate)",
            prompt_cost="0.000002",
            completion_cost_details={"foo": 0},
            match_path=["string"],
            match_pattern="^gpt-4o$",
            model_config_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            prompt_cost_details={"cache_read": "0.000001"},
            prompt_tokens_above=0,
            provider="openai",
            start_time=parse_datetime("2019-12-27T18:11:19.117Z"),
        )
        assert_matches_type(ModelPrice, model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Langsmith) -> None:

        response = client.model_prices.with_raw_response.update(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            completion_cost="0.000008",
            name="gpt-4o (negotiated rate)",
            prompt_cost="0.000002",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_price = response.parse()
        assert_matches_type(ModelPrice, model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Langsmith) -> None:
        with client.model_prices.with_streaming_response.update(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            completion_cost="0.000008",
            name="gpt-4o (negotiated rate)",
            prompt_cost="0.000002",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_price = response.parse()
            assert_matches_type(ModelPrice, model_price, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.model_prices.with_raw_response.update(
                id="",
                completion_cost="0.000008",
                name="gpt-4o (negotiated rate)",
                prompt_cost="0.000002",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Langsmith) -> None:
        model_price = client.model_prices.list()
        assert_matches_type(SyncItemsCursorGetPagination[ModelPrice], model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Langsmith) -> None:
        model_price = client.model_prices.list(
            cursor="cursor",
            model_config_id=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            page_size=1,
        )
        assert_matches_type(SyncItemsCursorGetPagination[ModelPrice], model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Langsmith) -> None:

        response = client.model_prices.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_price = response.parse()
        assert_matches_type(SyncItemsCursorGetPagination[ModelPrice], model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Langsmith) -> None:
        with client.model_prices.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_price = response.parse()
            assert_matches_type(SyncItemsCursorGetPagination[ModelPrice], model_price, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Langsmith) -> None:
        model_price = client.model_prices.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert model_price is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Langsmith) -> None:

        response = client.model_prices.with_raw_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_price = response.parse()
        assert model_price is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Langsmith) -> None:
        with client.model_prices.with_streaming_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_price = response.parse()
            assert model_price is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.model_prices.with_raw_response.delete(
                "",
            )


class TestAsyncModelPrices:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncLangsmith) -> None:
        model_price = await async_client.model_prices.create(
            completion_cost="0.000008",
            name="gpt-4o (negotiated rate)",
            prompt_cost="0.000002",
        )
        assert_matches_type(ModelPrice, model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncLangsmith) -> None:
        model_price = await async_client.model_prices.create(
            completion_cost="0.000008",
            name="gpt-4o (negotiated rate)",
            prompt_cost="0.000002",
            completion_cost_details={"foo": 0},
            match_path=["string"],
            match_pattern="^gpt-4o$",
            model_config_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            prompt_cost_details={"cache_read": "0.000001"},
            prompt_tokens_above=0,
            provider="openai",
            start_time=parse_datetime("2019-12-27T18:11:19.117Z"),
        )
        assert_matches_type(ModelPrice, model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.model_prices.with_raw_response.create(
            completion_cost="0.000008",
            name="gpt-4o (negotiated rate)",
            prompt_cost="0.000002",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_price = await response.parse()
        assert_matches_type(ModelPrice, model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncLangsmith) -> None:
        async with async_client.model_prices.with_streaming_response.create(
            completion_cost="0.000008",
            name="gpt-4o (negotiated rate)",
            prompt_cost="0.000002",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_price = await response.parse()
            assert_matches_type(ModelPrice, model_price, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncLangsmith) -> None:
        model_price = await async_client.model_prices.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(ModelPrice, model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.model_prices.with_raw_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_price = await response.parse()
        assert_matches_type(ModelPrice, model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncLangsmith) -> None:
        async with async_client.model_prices.with_streaming_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_price = await response.parse()
            assert_matches_type(ModelPrice, model_price, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.model_prices.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncLangsmith) -> None:
        model_price = await async_client.model_prices.update(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            completion_cost="0.000008",
            name="gpt-4o (negotiated rate)",
            prompt_cost="0.000002",
        )
        assert_matches_type(ModelPrice, model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncLangsmith) -> None:
        model_price = await async_client.model_prices.update(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            completion_cost="0.000008",
            name="gpt-4o (negotiated rate)",
            prompt_cost="0.000002",
            completion_cost_details={"foo": 0},
            match_path=["string"],
            match_pattern="^gpt-4o$",
            model_config_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            prompt_cost_details={"cache_read": "0.000001"},
            prompt_tokens_above=0,
            provider="openai",
            start_time=parse_datetime("2019-12-27T18:11:19.117Z"),
        )
        assert_matches_type(ModelPrice, model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.model_prices.with_raw_response.update(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            completion_cost="0.000008",
            name="gpt-4o (negotiated rate)",
            prompt_cost="0.000002",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_price = await response.parse()
        assert_matches_type(ModelPrice, model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncLangsmith) -> None:
        async with async_client.model_prices.with_streaming_response.update(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            completion_cost="0.000008",
            name="gpt-4o (negotiated rate)",
            prompt_cost="0.000002",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_price = await response.parse()
            assert_matches_type(ModelPrice, model_price, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.model_prices.with_raw_response.update(
                id="",
                completion_cost="0.000008",
                name="gpt-4o (negotiated rate)",
                prompt_cost="0.000002",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncLangsmith) -> None:
        model_price = await async_client.model_prices.list()
        assert_matches_type(AsyncItemsCursorGetPagination[ModelPrice], model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncLangsmith) -> None:
        model_price = await async_client.model_prices.list(
            cursor="cursor",
            model_config_id=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            page_size=1,
        )
        assert_matches_type(AsyncItemsCursorGetPagination[ModelPrice], model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.model_prices.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_price = await response.parse()
        assert_matches_type(AsyncItemsCursorGetPagination[ModelPrice], model_price, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncLangsmith) -> None:
        async with async_client.model_prices.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_price = await response.parse()
            assert_matches_type(AsyncItemsCursorGetPagination[ModelPrice], model_price, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncLangsmith) -> None:
        model_price = await async_client.model_prices.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert model_price is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.model_prices.with_raw_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_price = await response.parse()
        assert model_price is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncLangsmith) -> None:
        async with async_client.model_prices.with_streaming_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_price = await response.parse()
            assert model_price is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.model_prices.with_raw_response.delete(
                "",
            )
