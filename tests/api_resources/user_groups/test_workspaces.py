# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from langsmith import Langsmith, AsyncLangsmith
from tests.utils import assert_matches_type
from langsmith.pagination import SyncItemsCursorGetPagination, AsyncItemsCursorGetPagination
from langsmith.types.user_groups import (
    UserGroupWorkspaceGrant,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestWorkspaces:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Langsmith) -> None:
        workspace = client.user_groups.workspaces.create(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            role_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(UserGroupWorkspaceGrant, workspace, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Langsmith) -> None:

        response = client.user_groups.workspaces.with_raw_response.create(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            role_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        workspace = response.parse()
        assert_matches_type(UserGroupWorkspaceGrant, workspace, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Langsmith) -> None:
        with client.user_groups.workspaces.with_streaming_response.create(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            role_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            workspace = response.parse()
            assert_matches_type(UserGroupWorkspaceGrant, workspace, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            client.user_groups.workspaces.with_raw_response.create(
                user_group_id="",
                role_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Langsmith) -> None:
        workspace = client.user_groups.workspaces.retrieve(
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(UserGroupWorkspaceGrant, workspace, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Langsmith) -> None:

        response = client.user_groups.workspaces.with_raw_response.retrieve(
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        workspace = response.parse()
        assert_matches_type(UserGroupWorkspaceGrant, workspace, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Langsmith) -> None:
        with client.user_groups.workspaces.with_streaming_response.retrieve(
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            workspace = response.parse()
            assert_matches_type(UserGroupWorkspaceGrant, workspace, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            client.user_groups.workspaces.with_raw_response.retrieve(
                workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                user_group_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `workspace_id` but received ''"):
            client.user_groups.workspaces.with_raw_response.retrieve(
                workspace_id="",
                user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Langsmith) -> None:
        workspace = client.user_groups.workspaces.update(
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            role_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(UserGroupWorkspaceGrant, workspace, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Langsmith) -> None:

        response = client.user_groups.workspaces.with_raw_response.update(
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            role_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        workspace = response.parse()
        assert_matches_type(UserGroupWorkspaceGrant, workspace, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Langsmith) -> None:
        with client.user_groups.workspaces.with_streaming_response.update(
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            role_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            workspace = response.parse()
            assert_matches_type(UserGroupWorkspaceGrant, workspace, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            client.user_groups.workspaces.with_raw_response.update(
                workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                user_group_id="",
                role_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `workspace_id` but received ''"):
            client.user_groups.workspaces.with_raw_response.update(
                workspace_id="",
                user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                role_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Langsmith) -> None:
        workspace = client.user_groups.workspaces.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(SyncItemsCursorGetPagination[UserGroupWorkspaceGrant], workspace, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Langsmith) -> None:
        workspace = client.user_groups.workspaces.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            cursor="cursor",
            page_size=1,
        )
        assert_matches_type(SyncItemsCursorGetPagination[UserGroupWorkspaceGrant], workspace, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Langsmith) -> None:

        response = client.user_groups.workspaces.with_raw_response.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        workspace = response.parse()
        assert_matches_type(SyncItemsCursorGetPagination[UserGroupWorkspaceGrant], workspace, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Langsmith) -> None:
        with client.user_groups.workspaces.with_streaming_response.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            workspace = response.parse()
            assert_matches_type(SyncItemsCursorGetPagination[UserGroupWorkspaceGrant], workspace, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            client.user_groups.workspaces.with_raw_response.list(
                user_group_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Langsmith) -> None:
        workspace = client.user_groups.workspaces.delete(
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert workspace is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Langsmith) -> None:

        response = client.user_groups.workspaces.with_raw_response.delete(
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        workspace = response.parse()
        assert workspace is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Langsmith) -> None:
        with client.user_groups.workspaces.with_streaming_response.delete(
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            workspace = response.parse()
            assert workspace is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            client.user_groups.workspaces.with_raw_response.delete(
                workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                user_group_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `workspace_id` but received ''"):
            client.user_groups.workspaces.with_raw_response.delete(
                workspace_id="",
                user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )


class TestAsyncWorkspaces:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncLangsmith) -> None:
        workspace = await async_client.user_groups.workspaces.create(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            role_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(UserGroupWorkspaceGrant, workspace, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.user_groups.workspaces.with_raw_response.create(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            role_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        workspace = await response.parse()
        assert_matches_type(UserGroupWorkspaceGrant, workspace, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncLangsmith) -> None:
        async with async_client.user_groups.workspaces.with_streaming_response.create(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            role_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            workspace = await response.parse()
            assert_matches_type(UserGroupWorkspaceGrant, workspace, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            await async_client.user_groups.workspaces.with_raw_response.create(
                user_group_id="",
                role_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncLangsmith) -> None:
        workspace = await async_client.user_groups.workspaces.retrieve(
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(UserGroupWorkspaceGrant, workspace, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.user_groups.workspaces.with_raw_response.retrieve(
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        workspace = await response.parse()
        assert_matches_type(UserGroupWorkspaceGrant, workspace, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncLangsmith) -> None:
        async with async_client.user_groups.workspaces.with_streaming_response.retrieve(
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            workspace = await response.parse()
            assert_matches_type(UserGroupWorkspaceGrant, workspace, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            await async_client.user_groups.workspaces.with_raw_response.retrieve(
                workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                user_group_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `workspace_id` but received ''"):
            await async_client.user_groups.workspaces.with_raw_response.retrieve(
                workspace_id="",
                user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncLangsmith) -> None:
        workspace = await async_client.user_groups.workspaces.update(
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            role_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(UserGroupWorkspaceGrant, workspace, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.user_groups.workspaces.with_raw_response.update(
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            role_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        workspace = await response.parse()
        assert_matches_type(UserGroupWorkspaceGrant, workspace, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncLangsmith) -> None:
        async with async_client.user_groups.workspaces.with_streaming_response.update(
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            role_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            workspace = await response.parse()
            assert_matches_type(UserGroupWorkspaceGrant, workspace, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            await async_client.user_groups.workspaces.with_raw_response.update(
                workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                user_group_id="",
                role_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `workspace_id` but received ''"):
            await async_client.user_groups.workspaces.with_raw_response.update(
                workspace_id="",
                user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                role_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncLangsmith) -> None:
        workspace = await async_client.user_groups.workspaces.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(AsyncItemsCursorGetPagination[UserGroupWorkspaceGrant], workspace, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncLangsmith) -> None:
        workspace = await async_client.user_groups.workspaces.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            cursor="cursor",
            page_size=1,
        )
        assert_matches_type(AsyncItemsCursorGetPagination[UserGroupWorkspaceGrant], workspace, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.user_groups.workspaces.with_raw_response.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        workspace = await response.parse()
        assert_matches_type(AsyncItemsCursorGetPagination[UserGroupWorkspaceGrant], workspace, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncLangsmith) -> None:
        async with async_client.user_groups.workspaces.with_streaming_response.list(
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            workspace = await response.parse()
            assert_matches_type(AsyncItemsCursorGetPagination[UserGroupWorkspaceGrant], workspace, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            await async_client.user_groups.workspaces.with_raw_response.list(
                user_group_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncLangsmith) -> None:
        workspace = await async_client.user_groups.workspaces.delete(
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert workspace is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.user_groups.workspaces.with_raw_response.delete(
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        workspace = await response.parse()
        assert workspace is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncLangsmith) -> None:
        async with async_client.user_groups.workspaces.with_streaming_response.delete(
            workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            workspace = await response.parse()
            assert workspace is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_group_id` but received ''"):
            await async_client.user_groups.workspaces.with_raw_response.delete(
                workspace_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                user_group_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `workspace_id` but received ''"):
            await async_client.user_groups.workspaces.with_raw_response.delete(
                workspace_id="",
                user_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )
