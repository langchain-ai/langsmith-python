# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from langsmith import Langsmith, AsyncLangsmith
from tests.utils import assert_matches_type
from langsmith.pagination import SyncItemsCursorGetPagination, AsyncItemsCursorGetPagination
from langsmith.types.annotation_queues import (
    ReviewerListResponse,
    ReviewerCreateResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestReviewers:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Langsmith) -> None:
        reviewer = client.annotation_queues.reviewers.create(
            queue_id="queue_id",
            identity_id="identity_id",
        )
        assert_matches_type(ReviewerCreateResponse, reviewer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Langsmith) -> None:
        reviewer = client.annotation_queues.reviewers.create(
            queue_id="queue_id",
            identity_id="identity_id",
            should_redistribute=True,
        )
        assert_matches_type(ReviewerCreateResponse, reviewer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Langsmith) -> None:

        response = client.annotation_queues.reviewers.with_raw_response.create(
            queue_id="queue_id",
            identity_id="identity_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        reviewer = response.parse()
        assert_matches_type(ReviewerCreateResponse, reviewer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Langsmith) -> None:
        with client.annotation_queues.reviewers.with_streaming_response.create(
            queue_id="queue_id",
            identity_id="identity_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            reviewer = response.parse()
            assert_matches_type(ReviewerCreateResponse, reviewer, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `queue_id` but received ''"):
            client.annotation_queues.reviewers.with_raw_response.create(
                queue_id="",
                identity_id="identity_id",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Langsmith) -> None:
        reviewer = client.annotation_queues.reviewers.list(
            queue_id="queue_id",
        )
        assert_matches_type(SyncItemsCursorGetPagination[ReviewerListResponse], reviewer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Langsmith) -> None:
        reviewer = client.annotation_queues.reviewers.list(
            queue_id="queue_id",
            cursor="cursor",
            page_size=0,
        )
        assert_matches_type(SyncItemsCursorGetPagination[ReviewerListResponse], reviewer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Langsmith) -> None:

        response = client.annotation_queues.reviewers.with_raw_response.list(
            queue_id="queue_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        reviewer = response.parse()
        assert_matches_type(SyncItemsCursorGetPagination[ReviewerListResponse], reviewer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Langsmith) -> None:
        with client.annotation_queues.reviewers.with_streaming_response.list(
            queue_id="queue_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            reviewer = response.parse()
            assert_matches_type(SyncItemsCursorGetPagination[ReviewerListResponse], reviewer, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `queue_id` but received ''"):
            client.annotation_queues.reviewers.with_raw_response.list(
                queue_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Langsmith) -> None:
        reviewer = client.annotation_queues.reviewers.delete(
            identity_id="identity_id",
            queue_id="queue_id",
        )
        assert reviewer is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Langsmith) -> None:

        response = client.annotation_queues.reviewers.with_raw_response.delete(
            identity_id="identity_id",
            queue_id="queue_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        reviewer = response.parse()
        assert reviewer is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Langsmith) -> None:
        with client.annotation_queues.reviewers.with_streaming_response.delete(
            identity_id="identity_id",
            queue_id="queue_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            reviewer = response.parse()
            assert reviewer is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `queue_id` but received ''"):
            client.annotation_queues.reviewers.with_raw_response.delete(
                identity_id="identity_id",
                queue_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `identity_id` but received ''"):
            client.annotation_queues.reviewers.with_raw_response.delete(
                identity_id="",
                queue_id="queue_id",
            )


class TestAsyncReviewers:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncLangsmith) -> None:
        reviewer = await async_client.annotation_queues.reviewers.create(
            queue_id="queue_id",
            identity_id="identity_id",
        )
        assert_matches_type(ReviewerCreateResponse, reviewer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncLangsmith) -> None:
        reviewer = await async_client.annotation_queues.reviewers.create(
            queue_id="queue_id",
            identity_id="identity_id",
            should_redistribute=True,
        )
        assert_matches_type(ReviewerCreateResponse, reviewer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.annotation_queues.reviewers.with_raw_response.create(
            queue_id="queue_id",
            identity_id="identity_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        reviewer = await response.parse()
        assert_matches_type(ReviewerCreateResponse, reviewer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncLangsmith) -> None:
        async with async_client.annotation_queues.reviewers.with_streaming_response.create(
            queue_id="queue_id",
            identity_id="identity_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            reviewer = await response.parse()
            assert_matches_type(ReviewerCreateResponse, reviewer, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `queue_id` but received ''"):
            await async_client.annotation_queues.reviewers.with_raw_response.create(
                queue_id="",
                identity_id="identity_id",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncLangsmith) -> None:
        reviewer = await async_client.annotation_queues.reviewers.list(
            queue_id="queue_id",
        )
        assert_matches_type(AsyncItemsCursorGetPagination[ReviewerListResponse], reviewer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncLangsmith) -> None:
        reviewer = await async_client.annotation_queues.reviewers.list(
            queue_id="queue_id",
            cursor="cursor",
            page_size=0,
        )
        assert_matches_type(AsyncItemsCursorGetPagination[ReviewerListResponse], reviewer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.annotation_queues.reviewers.with_raw_response.list(
            queue_id="queue_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        reviewer = await response.parse()
        assert_matches_type(AsyncItemsCursorGetPagination[ReviewerListResponse], reviewer, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncLangsmith) -> None:
        async with async_client.annotation_queues.reviewers.with_streaming_response.list(
            queue_id="queue_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            reviewer = await response.parse()
            assert_matches_type(AsyncItemsCursorGetPagination[ReviewerListResponse], reviewer, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `queue_id` but received ''"):
            await async_client.annotation_queues.reviewers.with_raw_response.list(
                queue_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncLangsmith) -> None:
        reviewer = await async_client.annotation_queues.reviewers.delete(
            identity_id="identity_id",
            queue_id="queue_id",
        )
        assert reviewer is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.annotation_queues.reviewers.with_raw_response.delete(
            identity_id="identity_id",
            queue_id="queue_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        reviewer = await response.parse()
        assert reviewer is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncLangsmith) -> None:
        async with async_client.annotation_queues.reviewers.with_streaming_response.delete(
            identity_id="identity_id",
            queue_id="queue_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            reviewer = await response.parse()
            assert reviewer is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `queue_id` but received ''"):
            await async_client.annotation_queues.reviewers.with_raw_response.delete(
                identity_id="identity_id",
                queue_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `identity_id` but received ''"):
            await async_client.annotation_queues.reviewers.with_raw_response.delete(
                identity_id="",
                queue_id="queue_id",
            )
