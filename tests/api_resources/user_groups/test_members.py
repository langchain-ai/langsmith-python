# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from langsmith import Langsmith, AsyncLangsmith
from tests.utils import assert_matches_type
from langsmith.pagination import SyncItemsCursorGetPagination, AsyncItemsCursorGetPagination
from langsmith.types.user_groups import (
    MemberAddResponse,
    MemberListResponse,
    MemberListWorkspaceResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestMembers:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Langsmith) -> None:
        member = client.user_groups.members.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(SyncItemsCursorGetPagination[MemberListResponse], member, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Langsmith) -> None:
        member = client.user_groups.members.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            cursor="cursor",
            page_size=1,
        )
        assert_matches_type(SyncItemsCursorGetPagination[MemberListResponse], member, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Langsmith) -> None:

        response = client.user_groups.members.with_raw_response.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        member = response.parse()
        assert_matches_type(SyncItemsCursorGetPagination[MemberListResponse], member, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Langsmith) -> None:
        with client.user_groups.members.with_streaming_response.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            member = response.parse()
            assert_matches_type(SyncItemsCursorGetPagination[MemberListResponse], member, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            client.user_groups.members.with_raw_response.list(
                user_group_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Langsmith) -> None:
        member = client.user_groups.members.delete(
            identity_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert member is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Langsmith) -> None:

        response = client.user_groups.members.with_raw_response.delete(
            identity_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        member = response.parse()
        assert member is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Langsmith) -> None:
        with client.user_groups.members.with_streaming_response.delete(
            identity_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            member = response.parse()
            assert member is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            client.user_groups.members.with_raw_response.delete(
                identity_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                user_group_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `identity_id` but received ''"):
            client.user_groups.members.with_raw_response.delete(
                identity_id="",
                user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_add(self, client: Langsmith) -> None:
        member = client.user_groups.members.add(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            identity_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
        )
        assert_matches_type(MemberAddResponse, member, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_add(self, client: Langsmith) -> None:

        response = client.user_groups.members.with_raw_response.add(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            identity_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        member = response.parse()
        assert_matches_type(MemberAddResponse, member, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_add(self, client: Langsmith) -> None:
        with client.user_groups.members.with_streaming_response.add(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            identity_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            member = response.parse()
            assert_matches_type(MemberAddResponse, member, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_add(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            client.user_groups.members.with_raw_response.add(
                user_group_id="",
                identity_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_workspace(self, client: Langsmith) -> None:
        member = client.user_groups.members.list_workspace(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(SyncItemsCursorGetPagination[MemberListWorkspaceResponse], member, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_workspace_with_all_params(self, client: Langsmith) -> None:
        member = client.user_groups.members.list_workspace(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            cursor="cursor",
            page_size=1,
        )
        assert_matches_type(SyncItemsCursorGetPagination[MemberListWorkspaceResponse], member, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_workspace(self, client: Langsmith) -> None:

        response = client.user_groups.members.with_raw_response.list_workspace(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        member = response.parse()
        assert_matches_type(SyncItemsCursorGetPagination[MemberListWorkspaceResponse], member, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_workspace(self, client: Langsmith) -> None:
        with client.user_groups.members.with_streaming_response.list_workspace(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            member = response.parse()
            assert_matches_type(SyncItemsCursorGetPagination[MemberListWorkspaceResponse], member, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list_workspace(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            client.user_groups.members.with_raw_response.list_workspace(
                user_group_id="",
            )


class TestAsyncMembers:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncLangsmith) -> None:
        member = await async_client.user_groups.members.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(AsyncItemsCursorGetPagination[MemberListResponse], member, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncLangsmith) -> None:
        member = await async_client.user_groups.members.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            cursor="cursor",
            page_size=1,
        )
        assert_matches_type(AsyncItemsCursorGetPagination[MemberListResponse], member, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.user_groups.members.with_raw_response.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        member = await response.parse()
        assert_matches_type(AsyncItemsCursorGetPagination[MemberListResponse], member, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncLangsmith) -> None:
        async with async_client.user_groups.members.with_streaming_response.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            member = await response.parse()
            assert_matches_type(AsyncItemsCursorGetPagination[MemberListResponse], member, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            await async_client.user_groups.members.with_raw_response.list(
                user_group_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncLangsmith) -> None:
        member = await async_client.user_groups.members.delete(
            identity_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert member is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.user_groups.members.with_raw_response.delete(
            identity_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        member = await response.parse()
        assert member is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncLangsmith) -> None:
        async with async_client.user_groups.members.with_streaming_response.delete(
            identity_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            member = await response.parse()
            assert member is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            await async_client.user_groups.members.with_raw_response.delete(
                identity_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                user_group_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `identity_id` but received ''"):
            await async_client.user_groups.members.with_raw_response.delete(
                identity_id="",
                user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_add(self, async_client: AsyncLangsmith) -> None:
        member = await async_client.user_groups.members.add(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            identity_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
        )
        assert_matches_type(MemberAddResponse, member, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_add(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.user_groups.members.with_raw_response.add(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            identity_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        member = await response.parse()
        assert_matches_type(MemberAddResponse, member, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_add(self, async_client: AsyncLangsmith) -> None:
        async with async_client.user_groups.members.with_streaming_response.add(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            identity_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            member = await response.parse()
            assert_matches_type(MemberAddResponse, member, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_add(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            await async_client.user_groups.members.with_raw_response.add(
                user_group_id="",
                identity_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_workspace(self, async_client: AsyncLangsmith) -> None:
        member = await async_client.user_groups.members.list_workspace(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(AsyncItemsCursorGetPagination[MemberListWorkspaceResponse], member, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_workspace_with_all_params(self, async_client: AsyncLangsmith) -> None:
        member = await async_client.user_groups.members.list_workspace(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            cursor="cursor",
            page_size=1,
        )
        assert_matches_type(AsyncItemsCursorGetPagination[MemberListWorkspaceResponse], member, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_workspace(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.user_groups.members.with_raw_response.list_workspace(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        member = await response.parse()
        assert_matches_type(AsyncItemsCursorGetPagination[MemberListWorkspaceResponse], member, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_workspace(self, async_client: AsyncLangsmith) -> None:
        async with async_client.user_groups.members.with_streaming_response.list_workspace(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            member = await response.parse()
            assert_matches_type(AsyncItemsCursorGetPagination[MemberListWorkspaceResponse], member, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list_workspace(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            await async_client.user_groups.members.with_raw_response.list_workspace(
                user_group_id="",
            )
