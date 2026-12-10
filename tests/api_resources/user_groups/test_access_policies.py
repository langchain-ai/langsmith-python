# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from langsmith import Langsmith, AsyncLangsmith
from tests.utils import assert_matches_type
from langsmith.pagination import SyncItemsCursorGetPagination, AsyncItemsCursorGetPagination
from langsmith.types.user_groups import (
    UserGroupAccessPolicy,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAccessPolicies:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Langsmith) -> None:
        access_policy = client.user_groups.access_policies.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(SyncItemsCursorGetPagination[UserGroupAccessPolicy], access_policy, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Langsmith) -> None:
        access_policy = client.user_groups.access_policies.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            cursor="cursor",
            page_size=1,
        )
        assert_matches_type(SyncItemsCursorGetPagination[UserGroupAccessPolicy], access_policy, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Langsmith) -> None:

        response = client.user_groups.access_policies.with_raw_response.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        access_policy = response.parse()
        assert_matches_type(SyncItemsCursorGetPagination[UserGroupAccessPolicy], access_policy, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Langsmith) -> None:
        with client.user_groups.access_policies.with_streaming_response.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            access_policy = response.parse()
            assert_matches_type(SyncItemsCursorGetPagination[UserGroupAccessPolicy], access_policy, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            client.user_groups.access_policies.with_raw_response.list(
                user_group_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Langsmith) -> None:
        access_policy = client.user_groups.access_policies.delete(
            access_policy_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert access_policy is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete_with_all_params(self, client: Langsmith) -> None:
        access_policy = client.user_groups.access_policies.delete(
            access_policy_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert access_policy is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Langsmith) -> None:

        response = client.user_groups.access_policies.with_raw_response.delete(
            access_policy_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        access_policy = response.parse()
        assert access_policy is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Langsmith) -> None:
        with client.user_groups.access_policies.with_streaming_response.delete(
            access_policy_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            access_policy = response.parse()
            assert access_policy is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            client.user_groups.access_policies.with_raw_response.delete(
                access_policy_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                user_group_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `access_policy_id` but received ''"):
            client.user_groups.access_policies.with_raw_response.delete(
                access_policy_id="",
                user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_attach(self, client: Langsmith) -> None:
        access_policy = client.user_groups.access_policies.attach(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            access_policy_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(UserGroupAccessPolicy, access_policy, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_attach_with_all_params(self, client: Langsmith) -> None:
        access_policy = client.user_groups.access_policies.attach(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            access_policy_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(UserGroupAccessPolicy, access_policy, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_attach(self, client: Langsmith) -> None:

        response = client.user_groups.access_policies.with_raw_response.attach(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            access_policy_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        access_policy = response.parse()
        assert_matches_type(UserGroupAccessPolicy, access_policy, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_attach(self, client: Langsmith) -> None:
        with client.user_groups.access_policies.with_streaming_response.attach(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            access_policy_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            access_policy = response.parse()
            assert_matches_type(UserGroupAccessPolicy, access_policy, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_attach(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            client.user_groups.access_policies.with_raw_response.attach(
                user_group_id="",
                access_policy_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )


class TestAsyncAccessPolicies:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncLangsmith) -> None:
        access_policy = await async_client.user_groups.access_policies.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(AsyncItemsCursorGetPagination[UserGroupAccessPolicy], access_policy, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncLangsmith) -> None:
        access_policy = await async_client.user_groups.access_policies.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            cursor="cursor",
            page_size=1,
        )
        assert_matches_type(AsyncItemsCursorGetPagination[UserGroupAccessPolicy], access_policy, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.user_groups.access_policies.with_raw_response.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        access_policy = await response.parse()
        assert_matches_type(AsyncItemsCursorGetPagination[UserGroupAccessPolicy], access_policy, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncLangsmith) -> None:
        async with async_client.user_groups.access_policies.with_streaming_response.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            access_policy = await response.parse()
            assert_matches_type(AsyncItemsCursorGetPagination[UserGroupAccessPolicy], access_policy, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            await async_client.user_groups.access_policies.with_raw_response.list(
                user_group_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncLangsmith) -> None:
        access_policy = await async_client.user_groups.access_policies.delete(
            access_policy_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert access_policy is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete_with_all_params(self, async_client: AsyncLangsmith) -> None:
        access_policy = await async_client.user_groups.access_policies.delete(
            access_policy_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert access_policy is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.user_groups.access_policies.with_raw_response.delete(
            access_policy_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        access_policy = await response.parse()
        assert access_policy is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncLangsmith) -> None:
        async with async_client.user_groups.access_policies.with_streaming_response.delete(
            access_policy_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            access_policy = await response.parse()
            assert access_policy is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            await async_client.user_groups.access_policies.with_raw_response.delete(
                access_policy_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                user_group_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `access_policy_id` but received ''"):
            await async_client.user_groups.access_policies.with_raw_response.delete(
                access_policy_id="",
                user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_attach(self, async_client: AsyncLangsmith) -> None:
        access_policy = await async_client.user_groups.access_policies.attach(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            access_policy_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(UserGroupAccessPolicy, access_policy, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_attach_with_all_params(self, async_client: AsyncLangsmith) -> None:
        access_policy = await async_client.user_groups.access_policies.attach(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            access_policy_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(UserGroupAccessPolicy, access_policy, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_attach(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.user_groups.access_policies.with_raw_response.attach(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            access_policy_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        access_policy = await response.parse()
        assert_matches_type(UserGroupAccessPolicy, access_policy, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_attach(self, async_client: AsyncLangsmith) -> None:
        async with async_client.user_groups.access_policies.with_streaming_response.attach(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            access_policy_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            access_policy = await response.parse()
            assert_matches_type(UserGroupAccessPolicy, access_policy, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_attach(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            await async_client.user_groups.access_policies.with_raw_response.attach(
                user_group_id="",
                access_policy_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )
