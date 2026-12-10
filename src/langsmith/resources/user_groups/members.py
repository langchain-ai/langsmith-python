# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ..._httpx import httpx
from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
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
from ...types.user_groups import member_add_params, member_list_params, member_list_workspace_params
from ...types.user_groups.member_add_response import MemberAddResponse
from ...types.user_groups.member_list_response import MemberListResponse
from ...types.user_groups.member_list_workspace_response import MemberListWorkspaceResponse

__all__ = ["MembersResource", "AsyncMembersResource"]


class MembersResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> MembersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return MembersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> MembersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return MembersResourceWithStreamingResponse(self)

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
    ) -> SyncItemsCursorGetPagination[MemberListResponse]:
        """Lists the members of a user group.

        A page carries next_cursor, which is the
        value to send back as cursor for the next page, and null once the last page has
        been read. A cursor this endpoint did not issue for this user group starts again
        at the first page. An organization scoped user group needs
        organization:user-groups:read. A workspace scoped user group needs
        workspaces:user-groups:read in its workspace.

        Args:
          cursor: Where to resume, taken from the previous page

          page_size: Members per page

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        return self._get_api_list(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/members", user_group_id=user_group_id
            ),
            page=SyncItemsCursorGetPagination[MemberListResponse],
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
                    member_list_params.MemberListParams,
                ),
            ),
            model=MemberListResponse,
        )

    def delete(
        self,
        identity_id: str,
        *,
        user_group_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Removes an organization member from a user group, along with the workspace
        identities the user group recorded for them. Returns 204 also when the identity
        was not a member. Needs the same permissions as adding members.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        if not identity_id:
            raise ValueError(f"Expected a non-empty value for `identity_id` but received {identity_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/members/{identity_id}",
                user_group_id=user_group_id,
                identity_id=identity_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def add(
        self,
        user_group_id: str,
        *,
        identity_ids: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MemberAddResponse:
        """
        Adds organization members to a user group and returns a status for each
        identity: CREATED when it was added, UNCHANGED when it was already a member, and
        FAILED when it is not an organization identity in this organization. A workspace
        scoped user group only takes people who are members of its workspace, and also
        records their workspace identity. An organization scoped user group records each
        person's workspace identity in every workspace it is granted into. The other
        identities are still added. A workspace scoped user group needs
        workspaces:user-groups:manage-members in its workspace, and an organization
        scoped user group needs organization:user-groups:manage-members.

        Args:
          identity_ids: IdentityIDs are the organization identities of the users to add.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        return self._post(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/members", user_group_id=user_group_id
            ),
            body=maybe_transform({"identity_ids": identity_ids}, member_add_params.MemberAddParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MemberAddResponse,
        )

    def list_workspace(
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
    ) -> SyncItemsCursorGetPagination[MemberListWorkspaceResponse]:
        """Lists the workspace identities of a workspace scoped user group's members.

        A
        page carries next_cursor, which is the value to send back as cursor for the next
        page, and null once the last page has been read. A cursor this endpoint did not
        issue for this user group starts again at the first page. Needs
        workspaces:user-groups:read in the user group's workspace.

        Args:
          cursor: Where to resume, taken from the previous page

          page_size: Members per page

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        return self._get_api_list(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/workspace-members",
                user_group_id=user_group_id,
            ),
            page=SyncItemsCursorGetPagination[MemberListWorkspaceResponse],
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
                    member_list_workspace_params.MemberListWorkspaceParams,
                ),
            ),
            model=MemberListWorkspaceResponse,
        )


class AsyncMembersResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncMembersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return AsyncMembersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncMembersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return AsyncMembersResourceWithStreamingResponse(self)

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
    ) -> AsyncPaginator[MemberListResponse, AsyncItemsCursorGetPagination[MemberListResponse]]:
        """Lists the members of a user group.

        A page carries next_cursor, which is the
        value to send back as cursor for the next page, and null once the last page has
        been read. A cursor this endpoint did not issue for this user group starts again
        at the first page. An organization scoped user group needs
        organization:user-groups:read. A workspace scoped user group needs
        workspaces:user-groups:read in its workspace.

        Args:
          cursor: Where to resume, taken from the previous page

          page_size: Members per page

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        return self._get_api_list(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/members", user_group_id=user_group_id
            ),
            page=AsyncItemsCursorGetPagination[MemberListResponse],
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
                    member_list_params.MemberListParams,
                ),
            ),
            model=MemberListResponse,
        )

    async def delete(
        self,
        identity_id: str,
        *,
        user_group_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Removes an organization member from a user group, along with the workspace
        identities the user group recorded for them. Returns 204 also when the identity
        was not a member. Needs the same permissions as adding members.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        if not identity_id:
            raise ValueError(f"Expected a non-empty value for `identity_id` but received {identity_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/members/{identity_id}",
                user_group_id=user_group_id,
                identity_id=identity_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def add(
        self,
        user_group_id: str,
        *,
        identity_ids: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MemberAddResponse:
        """
        Adds organization members to a user group and returns a status for each
        identity: CREATED when it was added, UNCHANGED when it was already a member, and
        FAILED when it is not an organization identity in this organization. A workspace
        scoped user group only takes people who are members of its workspace, and also
        records their workspace identity. An organization scoped user group records each
        person's workspace identity in every workspace it is granted into. The other
        identities are still added. A workspace scoped user group needs
        workspaces:user-groups:manage-members in its workspace, and an organization
        scoped user group needs organization:user-groups:manage-members.

        Args:
          identity_ids: IdentityIDs are the organization identities of the users to add.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        return await self._post(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/members", user_group_id=user_group_id
            ),
            body=await async_maybe_transform({"identity_ids": identity_ids}, member_add_params.MemberAddParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MemberAddResponse,
        )

    def list_workspace(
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
    ) -> AsyncPaginator[MemberListWorkspaceResponse, AsyncItemsCursorGetPagination[MemberListWorkspaceResponse]]:
        """Lists the workspace identities of a workspace scoped user group's members.

        A
        page carries next_cursor, which is the value to send back as cursor for the next
        page, and null once the last page has been read. A cursor this endpoint did not
        issue for this user group starts again at the first page. Needs
        workspaces:user-groups:read in the user group's workspace.

        Args:
          cursor: Where to resume, taken from the previous page

          page_size: Members per page

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        return self._get_api_list(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/workspace-members",
                user_group_id=user_group_id,
            ),
            page=AsyncItemsCursorGetPagination[MemberListWorkspaceResponse],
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
                    member_list_workspace_params.MemberListWorkspaceParams,
                ),
            ),
            model=MemberListWorkspaceResponse,
        )


class MembersResourceWithRawResponse:
    def __init__(self, members: MembersResource) -> None:
        self._members = members

        self.list = to_raw_response_wrapper(
            members.list,
        )
        self.delete = to_raw_response_wrapper(
            members.delete,
        )
        self.add = to_raw_response_wrapper(
            members.add,
        )
        self.list_workspace = to_raw_response_wrapper(
            members.list_workspace,
        )


class AsyncMembersResourceWithRawResponse:
    def __init__(self, members: AsyncMembersResource) -> None:
        self._members = members

        self.list = async_to_raw_response_wrapper(
            members.list,
        )
        self.delete = async_to_raw_response_wrapper(
            members.delete,
        )
        self.add = async_to_raw_response_wrapper(
            members.add,
        )
        self.list_workspace = async_to_raw_response_wrapper(
            members.list_workspace,
        )


class MembersResourceWithStreamingResponse:
    def __init__(self, members: MembersResource) -> None:
        self._members = members

        self.list = to_streamed_response_wrapper(
            members.list,
        )
        self.delete = to_streamed_response_wrapper(
            members.delete,
        )
        self.add = to_streamed_response_wrapper(
            members.add,
        )
        self.list_workspace = to_streamed_response_wrapper(
            members.list_workspace,
        )


class AsyncMembersResourceWithStreamingResponse:
    def __init__(self, members: AsyncMembersResource) -> None:
        self._members = members

        self.list = async_to_streamed_response_wrapper(
            members.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            members.delete,
        )
        self.add = async_to_streamed_response_wrapper(
            members.add,
        )
        self.list_workspace = async_to_streamed_response_wrapper(
            members.list_workspace,
        )
