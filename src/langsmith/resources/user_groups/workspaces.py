# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ..._httpx import httpx
from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...pagination import SyncItemsCursorGetPagination, AsyncItemsCursorGetPagination
from ..._base_client import AsyncPaginator, make_request_options
from ...types.user_groups import workspace_list_params, workspace_create_params, workspace_update_params
from ...types.user_groups.user_group_workspace_grant import UserGroupWorkspaceGrant

__all__ = ["WorkspacesResource", "AsyncWorkspacesResource"]


class WorkspacesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> WorkspacesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return WorkspacesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> WorkspacesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return WorkspacesResourceWithStreamingResponse(self)

    def create(
        self,
        user_group_id: str,
        *,
        role_id: str,
        workspace_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserGroupWorkspaceGrant:
        """Gives an organization-wide user group a role in a workspace.

        User Group members
        who are members of the workspace get the role's permissions there, and their
        workspace identities are recorded as the user group's members in the workspace.
        The grant also creates the user group's workspace scoped user group in the
        workspace, named after the user group and the workspace id, with no members or
        access policies. A user group has at most one grant per workspace. A workspace
        scoped user group's grant is set when it is created, so it cannot be granted.
        Needs organization:user-groups:manage-grants.

        Args:
          role_id: RoleID is a workspace role: a built-in one, or a custom one in this
              organization.

          workspace_id: WorkspaceID is a workspace in this organization that the user group has no
              access to yet.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        return self._post(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/workspaces", user_group_id=user_group_id
            ),
            body=maybe_transform(
                {
                    "role_id": role_id,
                    "workspace_id": workspace_id,
                },
                workspace_create_params.WorkspaceCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserGroupWorkspaceGrant,
        )

    def retrieve(
        self,
        workspace_id: str,
        *,
        user_group_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserGroupWorkspaceGrant:
        """Gets an organization-wide user group's grant in one workspace.

        A workspace
        scoped user group returns 400, since its access to its own workspace is set when
        it is created. Needs organization:user-groups:read, or
        workspaces:user-groups:read in the workspace.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        if not workspace_id:
            raise ValueError(f"Expected a non-empty value for `workspace_id` but received {workspace_id!r}")
        return self._get(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/workspaces/{workspace_id}",
                user_group_id=user_group_id,
                workspace_id=workspace_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserGroupWorkspaceGrant,
        )

    def update(
        self,
        workspace_id: str,
        *,
        user_group_id: str,
        role_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserGroupWorkspaceGrant:
        """
        Changes an organization-wide user group's role in a workspace it has access to.
        User Group members get the new role's permissions there in place of the old
        role's. Access policies attached to the user group for the workspace stay
        attached. Needs organization:user-groups:manage-grants.

        Args:
          role_id: RoleID is a workspace role: a built-in one, or a custom one in this
              organization.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        if not workspace_id:
            raise ValueError(f"Expected a non-empty value for `workspace_id` but received {workspace_id!r}")
        return self._patch(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/workspaces/{workspace_id}",
                user_group_id=user_group_id,
                workspace_id=workspace_id,
            ),
            body=maybe_transform({"role_id": role_id}, workspace_update_params.WorkspaceUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserGroupWorkspaceGrant,
        )

    def list(
        self,
        user_group_id: str,
        *,
        cursor: str | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncItemsCursorGetPagination[UserGroupWorkspaceGrant]:
        """
        Lists the workspaces an organization-wide user group has access to and its role
        in each. A workspace scoped user group returns 400, since its access to its own
        workspace is set when it is created. A page carries next_cursor, which is the
        value to send back as cursor for the next page, and null once the last page has
        been read. A cursor this endpoint did not issue for this user group starts again
        at the first page. Needs organization:user-groups:read.

        Args:
          cursor: Where to resume, taken from the previous page

          page_size: Grants per page

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        return self._get_api_list(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/workspaces", user_group_id=user_group_id
            ),
            page=SyncItemsCursorGetPagination[UserGroupWorkspaceGrant],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "page_size": page_size,
                    },
                    workspace_list_params.WorkspaceListParams,
                ),
            ),
            model=UserGroupWorkspaceGrant,
        )

    def delete(
        self,
        workspace_id: str,
        *,
        user_group_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Removes an organization-wide user group's grant in a workspace.

        This also
        detaches the user group's access policies attached for that workspace and
        deletes the user group's workspace scoped user group there. Policies attached
        for every workspace stay. Returns 204 also when the user group had no access to
        the workspace. Needs organization:user-groups:manage-grants.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        if not workspace_id:
            raise ValueError(f"Expected a non-empty value for `workspace_id` but received {workspace_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/workspaces/{workspace_id}",
                user_group_id=user_group_id,
                workspace_id=workspace_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncWorkspacesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncWorkspacesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return AsyncWorkspacesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncWorkspacesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return AsyncWorkspacesResourceWithStreamingResponse(self)

    async def create(
        self,
        user_group_id: str,
        *,
        role_id: str,
        workspace_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserGroupWorkspaceGrant:
        """Gives an organization-wide user group a role in a workspace.

        User Group members
        who are members of the workspace get the role's permissions there, and their
        workspace identities are recorded as the user group's members in the workspace.
        The grant also creates the user group's workspace scoped user group in the
        workspace, named after the user group and the workspace id, with no members or
        access policies. A user group has at most one grant per workspace. A workspace
        scoped user group's grant is set when it is created, so it cannot be granted.
        Needs organization:user-groups:manage-grants.

        Args:
          role_id: RoleID is a workspace role: a built-in one, or a custom one in this
              organization.

          workspace_id: WorkspaceID is a workspace in this organization that the user group has no
              access to yet.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        return await self._post(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/workspaces", user_group_id=user_group_id
            ),
            body=await async_maybe_transform(
                {
                    "role_id": role_id,
                    "workspace_id": workspace_id,
                },
                workspace_create_params.WorkspaceCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserGroupWorkspaceGrant,
        )

    async def retrieve(
        self,
        workspace_id: str,
        *,
        user_group_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserGroupWorkspaceGrant:
        """Gets an organization-wide user group's grant in one workspace.

        A workspace
        scoped user group returns 400, since its access to its own workspace is set when
        it is created. Needs organization:user-groups:read, or
        workspaces:user-groups:read in the workspace.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        if not workspace_id:
            raise ValueError(f"Expected a non-empty value for `workspace_id` but received {workspace_id!r}")
        return await self._get(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/workspaces/{workspace_id}",
                user_group_id=user_group_id,
                workspace_id=workspace_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserGroupWorkspaceGrant,
        )

    async def update(
        self,
        workspace_id: str,
        *,
        user_group_id: str,
        role_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserGroupWorkspaceGrant:
        """
        Changes an organization-wide user group's role in a workspace it has access to.
        User Group members get the new role's permissions there in place of the old
        role's. Access policies attached to the user group for the workspace stay
        attached. Needs organization:user-groups:manage-grants.

        Args:
          role_id: RoleID is a workspace role: a built-in one, or a custom one in this
              organization.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        if not workspace_id:
            raise ValueError(f"Expected a non-empty value for `workspace_id` but received {workspace_id!r}")
        return await self._patch(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/workspaces/{workspace_id}",
                user_group_id=user_group_id,
                workspace_id=workspace_id,
            ),
            body=await async_maybe_transform({"role_id": role_id}, workspace_update_params.WorkspaceUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserGroupWorkspaceGrant,
        )

    def list(
        self,
        user_group_id: str,
        *,
        cursor: str | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[UserGroupWorkspaceGrant, AsyncItemsCursorGetPagination[UserGroupWorkspaceGrant]]:
        """
        Lists the workspaces an organization-wide user group has access to and its role
        in each. A workspace scoped user group returns 400, since its access to its own
        workspace is set when it is created. A page carries next_cursor, which is the
        value to send back as cursor for the next page, and null once the last page has
        been read. A cursor this endpoint did not issue for this user group starts again
        at the first page. Needs organization:user-groups:read.

        Args:
          cursor: Where to resume, taken from the previous page

          page_size: Grants per page

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        return self._get_api_list(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/workspaces", user_group_id=user_group_id
            ),
            page=AsyncItemsCursorGetPagination[UserGroupWorkspaceGrant],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "page_size": page_size,
                    },
                    workspace_list_params.WorkspaceListParams,
                ),
            ),
            model=UserGroupWorkspaceGrant,
        )

    async def delete(
        self,
        workspace_id: str,
        *,
        user_group_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Removes an organization-wide user group's grant in a workspace.

        This also
        detaches the user group's access policies attached for that workspace and
        deletes the user group's workspace scoped user group there. Policies attached
        for every workspace stay. Returns 204 also when the user group had no access to
        the workspace. Needs organization:user-groups:manage-grants.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        if not workspace_id:
            raise ValueError(f"Expected a non-empty value for `workspace_id` but received {workspace_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/workspaces/{workspace_id}",
                user_group_id=user_group_id,
                workspace_id=workspace_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class WorkspacesResourceWithRawResponse:
    def __init__(self, workspaces: WorkspacesResource) -> None:
        self._workspaces = workspaces

        self.create = to_raw_response_wrapper(
            workspaces.create,
        )
        self.retrieve = to_raw_response_wrapper(
            workspaces.retrieve,
        )
        self.update = to_raw_response_wrapper(
            workspaces.update,
        )
        self.list = to_raw_response_wrapper(
            workspaces.list,
        )
        self.delete = to_raw_response_wrapper(
            workspaces.delete,
        )


class AsyncWorkspacesResourceWithRawResponse:
    def __init__(self, workspaces: AsyncWorkspacesResource) -> None:
        self._workspaces = workspaces

        self.create = async_to_raw_response_wrapper(
            workspaces.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            workspaces.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            workspaces.update,
        )
        self.list = async_to_raw_response_wrapper(
            workspaces.list,
        )
        self.delete = async_to_raw_response_wrapper(
            workspaces.delete,
        )


class WorkspacesResourceWithStreamingResponse:
    def __init__(self, workspaces: WorkspacesResource) -> None:
        self._workspaces = workspaces

        self.create = to_streamed_response_wrapper(
            workspaces.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            workspaces.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            workspaces.update,
        )
        self.list = to_streamed_response_wrapper(
            workspaces.list,
        )
        self.delete = to_streamed_response_wrapper(
            workspaces.delete,
        )


class AsyncWorkspacesResourceWithStreamingResponse:
    def __init__(self, workspaces: AsyncWorkspacesResource) -> None:
        self._workspaces = workspaces

        self.create = async_to_streamed_response_wrapper(
            workspaces.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            workspaces.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            workspaces.update,
        )
        self.list = async_to_streamed_response_wrapper(
            workspaces.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            workspaces.delete,
        )
