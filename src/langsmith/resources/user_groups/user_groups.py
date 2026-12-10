# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from ...types import user_group_list_params, user_group_create_params, user_group_update_params
from .members import (
    MembersResource,
    AsyncMembersResource,
    MembersResourceWithRawResponse,
    AsyncMembersResourceWithRawResponse,
    MembersResourceWithStreamingResponse,
    AsyncMembersResourceWithStreamingResponse,
)
from ..._httpx import httpx
from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from .workspaces import (
    WorkspacesResource,
    AsyncWorkspacesResource,
    WorkspacesResourceWithRawResponse,
    AsyncWorkspacesResourceWithRawResponse,
    WorkspacesResourceWithStreamingResponse,
    AsyncWorkspacesResourceWithStreamingResponse,
)
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...pagination import SyncItemsCursorGetPagination, AsyncItemsCursorGetPagination
from ..._base_client import AsyncPaginator, make_request_options
from .access_policies import (
    AccessPoliciesResource,
    AsyncAccessPoliciesResource,
    AccessPoliciesResourceWithRawResponse,
    AsyncAccessPoliciesResourceWithRawResponse,
    AccessPoliciesResourceWithStreamingResponse,
    AsyncAccessPoliciesResourceWithStreamingResponse,
)
from ...types.user_group import UserGroup
from ...types.user_group_list_response import UserGroupListResponse

__all__ = ["UserGroupsResource", "AsyncUserGroupsResource"]


class UserGroupsResource(SyncAPIResource):
    @cached_property
    def members(self) -> MembersResource:
        return MembersResource(self._client)

    @cached_property
    def access_policies(self) -> AccessPoliciesResource:
        return AccessPoliciesResource(self._client)

    @cached_property
    def workspaces(self) -> WorkspacesResource:
        return WorkspacesResource(self._client)

    @cached_property
    def with_raw_response(self) -> UserGroupsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return UserGroupsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> UserGroupsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return UserGroupsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        name: str,
        description: str | Omit = omit,
        parent_user_group_id: str | Omit = omit,
        workspace_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserGroup:
        """Creates an organization-wide user group.

        Needs organization:user-groups:manage.
        Workspace scoped user groups are not created here: granting an organization-wide
        user group access to a workspace creates its workspace scoped user group there,
        so workspace_id and parent_user_group_id return 400.

        Args:
          name: Name of the user group. It must be unique among the organization's
              organization-wide user groups.

          description: Description of the user group. Defaults to empty.

          parent_user_group_id: Rejected with 400 for the same reason as workspace_id.

          workspace_id: Rejected with 400, so a request for a workspace user group does not create an
              organization-wide user group. Granting a user group a workspace creates its
              workspace user group.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/v1/platform/orgs/current/user-groups",
            body=maybe_transform(
                {
                    "name": name,
                    "description": description,
                    "parent_user_group_id": parent_user_group_id,
                    "workspace_id": workspace_id,
                },
                user_group_create_params.UserGroupCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserGroup,
        )

    def retrieve(
        self,
        user_group_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserGroup:
        """Gets one user group in the organization.

        An organization scoped user group needs
        organization:user-groups:read. A workspace scoped user group needs
        workspaces:user-groups:read in its workspace.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        return self._get(
            path_template("/api/v1/platform/orgs/current/user-groups/{user_group_id}", user_group_id=user_group_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserGroup,
        )

    def update(
        self,
        user_group_id: str,
        *,
        description: Optional[str] | Omit = omit,
        idp_group_name: Optional[str] | Omit = omit,
        idp_sync_enabled: bool | Omit = omit,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserGroup:
        """
        Renames an organization-wide user group or changes its description or IdP group
        mapping. Omitted fields are left unchanged, and a null description or
        idp_group_name clears it. idp_sync_enabled needs an IdP group. A workspace
        scoped user group returns 400: its workspace grant creates and deletes it. Needs
        organization:user-groups:manage.

        Args:
          description: Description is cleared by null.

          idp_group_name: IdpGroupName is cleared by null. Workspace scoped user groups cannot have one.

          idp_sync_enabled: IdpSyncEnabled can be true only while the user group has an IdpGroupName.

          name: Name is the new name. It must be unique among the organization's
              organization-wide user groups.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        return self._patch(
            path_template("/api/v1/platform/orgs/current/user-groups/{user_group_id}", user_group_id=user_group_id),
            body=maybe_transform(
                {
                    "description": description,
                    "idp_group_name": idp_group_name,
                    "idp_sync_enabled": idp_sync_enabled,
                    "name": name,
                },
                user_group_update_params.UserGroupUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserGroup,
        )

    def list(
        self,
        *,
        cursor: str | Omit = omit,
        identity_id: str | Omit = omit,
        page_size: int | Omit = omit,
        parent_user_group_id: str | Omit = omit,
        workspace_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncItemsCursorGetPagination[UserGroupListResponse]:
        """Lists the organization's user groups in name order.

        A page carries next_cursor,
        which is the value to send back as cursor for the next page, and null once the
        last page has been read. A cursor this endpoint did not issue, or one issued for
        different filters, starts again at the first page. Organization scoped user
        groups are listed when the caller has organization:user-groups:read. Workspace
        scoped user groups are listed only in workspaces where the caller has
        workspaces:user-groups:read. With workspace_id, the list has the workspace's own
        user groups and the organization scoped user groups granted into it, each with
        role_id and role_name; granted user groups are also listed when the caller has
        workspaces:user-groups:read in that workspace.

        Args:
          cursor: Where to resume, taken from the previous page

          identity_id: Only return user groups this organization identity is a direct member of

          page_size: User Groups per page

          parent_user_group_id: Only return workspace user groups under this organization-wide user group

          workspace_id: Only return user groups that belong to or are granted into this workspace

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/v1/platform/orgs/current/user-groups",
            page=SyncItemsCursorGetPagination[UserGroupListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "identity_id": identity_id,
                        "page_size": page_size,
                        "parent_user_group_id": parent_user_group_id,
                        "workspace_id": workspace_id,
                    },
                    user_group_list_params.UserGroupListParams,
                ),
            ),
            model=UserGroupListResponse,
        )

    def delete(
        self,
        user_group_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Deletes an organization-wide user group with its members, workspace grants and
        access policies, and the workspace scoped user groups under it. A workspace
        scoped user group returns 400: removing its parent's grant in the workspace
        deletes it. Returns 204 also when the user group does not exist. Needs
        organization:user-groups:manage.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/api/v1/platform/orgs/current/user-groups/{user_group_id}", user_group_id=user_group_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncUserGroupsResource(AsyncAPIResource):
    @cached_property
    def members(self) -> AsyncMembersResource:
        return AsyncMembersResource(self._client)

    @cached_property
    def access_policies(self) -> AsyncAccessPoliciesResource:
        return AsyncAccessPoliciesResource(self._client)

    @cached_property
    def workspaces(self) -> AsyncWorkspacesResource:
        return AsyncWorkspacesResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncUserGroupsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return AsyncUserGroupsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncUserGroupsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return AsyncUserGroupsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        name: str,
        description: str | Omit = omit,
        parent_user_group_id: str | Omit = omit,
        workspace_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserGroup:
        """Creates an organization-wide user group.

        Needs organization:user-groups:manage.
        Workspace scoped user groups are not created here: granting an organization-wide
        user group access to a workspace creates its workspace scoped user group there,
        so workspace_id and parent_user_group_id return 400.

        Args:
          name: Name of the user group. It must be unique among the organization's
              organization-wide user groups.

          description: Description of the user group. Defaults to empty.

          parent_user_group_id: Rejected with 400 for the same reason as workspace_id.

          workspace_id: Rejected with 400, so a request for a workspace user group does not create an
              organization-wide user group. Granting a user group a workspace creates its
              workspace user group.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/v1/platform/orgs/current/user-groups",
            body=await async_maybe_transform(
                {
                    "name": name,
                    "description": description,
                    "parent_user_group_id": parent_user_group_id,
                    "workspace_id": workspace_id,
                },
                user_group_create_params.UserGroupCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserGroup,
        )

    async def retrieve(
        self,
        user_group_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserGroup:
        """Gets one user group in the organization.

        An organization scoped user group needs
        organization:user-groups:read. A workspace scoped user group needs
        workspaces:user-groups:read in its workspace.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        return await self._get(
            path_template("/api/v1/platform/orgs/current/user-groups/{user_group_id}", user_group_id=user_group_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserGroup,
        )

    async def update(
        self,
        user_group_id: str,
        *,
        description: Optional[str] | Omit = omit,
        idp_group_name: Optional[str] | Omit = omit,
        idp_sync_enabled: bool | Omit = omit,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserGroup:
        """
        Renames an organization-wide user group or changes its description or IdP group
        mapping. Omitted fields are left unchanged, and a null description or
        idp_group_name clears it. idp_sync_enabled needs an IdP group. A workspace
        scoped user group returns 400: its workspace grant creates and deletes it. Needs
        organization:user-groups:manage.

        Args:
          description: Description is cleared by null.

          idp_group_name: IdpGroupName is cleared by null. Workspace scoped user groups cannot have one.

          idp_sync_enabled: IdpSyncEnabled can be true only while the user group has an IdpGroupName.

          name: Name is the new name. It must be unique among the organization's
              organization-wide user groups.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        return await self._patch(
            path_template("/api/v1/platform/orgs/current/user-groups/{user_group_id}", user_group_id=user_group_id),
            body=await async_maybe_transform(
                {
                    "description": description,
                    "idp_group_name": idp_group_name,
                    "idp_sync_enabled": idp_sync_enabled,
                    "name": name,
                },
                user_group_update_params.UserGroupUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserGroup,
        )

    def list(
        self,
        *,
        cursor: str | Omit = omit,
        identity_id: str | Omit = omit,
        page_size: int | Omit = omit,
        parent_user_group_id: str | Omit = omit,
        workspace_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[UserGroupListResponse, AsyncItemsCursorGetPagination[UserGroupListResponse]]:
        """Lists the organization's user groups in name order.

        A page carries next_cursor,
        which is the value to send back as cursor for the next page, and null once the
        last page has been read. A cursor this endpoint did not issue, or one issued for
        different filters, starts again at the first page. Organization scoped user
        groups are listed when the caller has organization:user-groups:read. Workspace
        scoped user groups are listed only in workspaces where the caller has
        workspaces:user-groups:read. With workspace_id, the list has the workspace's own
        user groups and the organization scoped user groups granted into it, each with
        role_id and role_name; granted user groups are also listed when the caller has
        workspaces:user-groups:read in that workspace.

        Args:
          cursor: Where to resume, taken from the previous page

          identity_id: Only return user groups this organization identity is a direct member of

          page_size: User Groups per page

          parent_user_group_id: Only return workspace user groups under this organization-wide user group

          workspace_id: Only return user groups that belong to or are granted into this workspace

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/v1/platform/orgs/current/user-groups",
            page=AsyncItemsCursorGetPagination[UserGroupListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "identity_id": identity_id,
                        "page_size": page_size,
                        "parent_user_group_id": parent_user_group_id,
                        "workspace_id": workspace_id,
                    },
                    user_group_list_params.UserGroupListParams,
                ),
            ),
            model=UserGroupListResponse,
        )

    async def delete(
        self,
        user_group_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Deletes an organization-wide user group with its members, workspace grants and
        access policies, and the workspace scoped user groups under it. A workspace
        scoped user group returns 400: removing its parent's grant in the workspace
        deletes it. Returns 204 also when the user group does not exist. Needs
        organization:user-groups:manage.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/api/v1/platform/orgs/current/user-groups/{user_group_id}", user_group_id=user_group_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class UserGroupsResourceWithRawResponse:
    def __init__(self, user_groups: UserGroupsResource) -> None:
        self._user_groups = user_groups

        self.create = to_raw_response_wrapper(
            user_groups.create,
        )
        self.retrieve = to_raw_response_wrapper(
            user_groups.retrieve,
        )
        self.update = to_raw_response_wrapper(
            user_groups.update,
        )
        self.list = to_raw_response_wrapper(
            user_groups.list,
        )
        self.delete = to_raw_response_wrapper(
            user_groups.delete,
        )

    @cached_property
    def members(self) -> MembersResourceWithRawResponse:
        return MembersResourceWithRawResponse(self._user_groups.members)

    @cached_property
    def access_policies(self) -> AccessPoliciesResourceWithRawResponse:
        return AccessPoliciesResourceWithRawResponse(self._user_groups.access_policies)

    @cached_property
    def workspaces(self) -> WorkspacesResourceWithRawResponse:
        return WorkspacesResourceWithRawResponse(self._user_groups.workspaces)


class AsyncUserGroupsResourceWithRawResponse:
    def __init__(self, user_groups: AsyncUserGroupsResource) -> None:
        self._user_groups = user_groups

        self.create = async_to_raw_response_wrapper(
            user_groups.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            user_groups.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            user_groups.update,
        )
        self.list = async_to_raw_response_wrapper(
            user_groups.list,
        )
        self.delete = async_to_raw_response_wrapper(
            user_groups.delete,
        )

    @cached_property
    def members(self) -> AsyncMembersResourceWithRawResponse:
        return AsyncMembersResourceWithRawResponse(self._user_groups.members)

    @cached_property
    def access_policies(self) -> AsyncAccessPoliciesResourceWithRawResponse:
        return AsyncAccessPoliciesResourceWithRawResponse(self._user_groups.access_policies)

    @cached_property
    def workspaces(self) -> AsyncWorkspacesResourceWithRawResponse:
        return AsyncWorkspacesResourceWithRawResponse(self._user_groups.workspaces)


class UserGroupsResourceWithStreamingResponse:
    def __init__(self, user_groups: UserGroupsResource) -> None:
        self._user_groups = user_groups

        self.create = to_streamed_response_wrapper(
            user_groups.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            user_groups.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            user_groups.update,
        )
        self.list = to_streamed_response_wrapper(
            user_groups.list,
        )
        self.delete = to_streamed_response_wrapper(
            user_groups.delete,
        )

    @cached_property
    def members(self) -> MembersResourceWithStreamingResponse:
        return MembersResourceWithStreamingResponse(self._user_groups.members)

    @cached_property
    def access_policies(self) -> AccessPoliciesResourceWithStreamingResponse:
        return AccessPoliciesResourceWithStreamingResponse(self._user_groups.access_policies)

    @cached_property
    def workspaces(self) -> WorkspacesResourceWithStreamingResponse:
        return WorkspacesResourceWithStreamingResponse(self._user_groups.workspaces)


class AsyncUserGroupsResourceWithStreamingResponse:
    def __init__(self, user_groups: AsyncUserGroupsResource) -> None:
        self._user_groups = user_groups

        self.create = async_to_streamed_response_wrapper(
            user_groups.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            user_groups.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            user_groups.update,
        )
        self.list = async_to_streamed_response_wrapper(
            user_groups.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            user_groups.delete,
        )

    @cached_property
    def members(self) -> AsyncMembersResourceWithStreamingResponse:
        return AsyncMembersResourceWithStreamingResponse(self._user_groups.members)

    @cached_property
    def access_policies(self) -> AsyncAccessPoliciesResourceWithStreamingResponse:
        return AsyncAccessPoliciesResourceWithStreamingResponse(self._user_groups.access_policies)

    @cached_property
    def workspaces(self) -> AsyncWorkspacesResourceWithStreamingResponse:
        return AsyncWorkspacesResourceWithStreamingResponse(self._user_groups.workspaces)
