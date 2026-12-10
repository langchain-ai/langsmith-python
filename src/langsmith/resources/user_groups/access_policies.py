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
from ...types.user_groups import access_policy_list_params, access_policy_attach_params, access_policy_delete_params
from ...types.user_groups.user_group_access_policy import UserGroupAccessPolicy

__all__ = ["AccessPoliciesResource", "AsyncAccessPoliciesResource"]


class AccessPoliciesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AccessPoliciesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return AccessPoliciesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AccessPoliciesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return AccessPoliciesResourceWithStreamingResponse(self)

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
    ) -> SyncItemsCursorGetPagination[UserGroupAccessPolicy]:
        """Lists the access policies attached to a user group.

        A page carries next_cursor,
        which is the value to send back as cursor for the next page, and null once the
        last page has been read. A cursor this endpoint did not issue for this user
        group starts again at the first page. An organization scoped user group needs
        organization:user-groups:read. A workspace scoped user group needs
        workspaces:user-groups:read in its workspace.

        Args:
          cursor: Where to resume, taken from the previous page

          page_size: Access policies per page

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        return self._get_api_list(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/access-policies", user_group_id=user_group_id
            ),
            page=SyncItemsCursorGetPagination[UserGroupAccessPolicy],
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
                    access_policy_list_params.AccessPolicyListParams,
                ),
            ),
            model=UserGroupAccessPolicy,
        )

    def delete(
        self,
        access_policy_id: str,
        *,
        user_group_id: str,
        workspace_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Detaches an access policy from a user group.

        A workspace scoped user group's
        policy is detached from its workspace. An organization-wide user group's policy
        is detached from the workspace_id given, or from every workspace the user group
        has access to when it is omitted. Returns 204 also when the policy was not
        attached. Needs the same permissions as attaching the policy.

        Args:
          workspace_id: Workspace the policy was attached in

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        if not access_policy_id:
            raise ValueError(f"Expected a non-empty value for `access_policy_id` but received {access_policy_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/access-policies/{access_policy_id}",
                user_group_id=user_group_id,
                access_policy_id=access_policy_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"workspace_id": workspace_id}, access_policy_delete_params.AccessPolicyDeleteParams
                ),
            ),
            cast_to=NoneType,
        )

    def attach(
        self,
        user_group_id: str,
        *,
        access_policy_id: str,
        workspace_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserGroupAccessPolicy:
        """Attaches an existing access policy in the organization to a user group.

        A
        workspace scoped user group's policy applies in its workspace. An
        organization-wide user group's policy applies in the workspace_id given, or in
        every workspace the user group has access to when it is omitted. Returns 201
        when the policy is attached, or 200 when it was already attached. A workspace
        scoped user group needs workspaces:user-groups:manage-policies in its workspace.
        An organization scoped user group needs
        organization:user-groups:manage-policies, and for a policy in one workspace the
        caller must also be a member of that workspace.

        Args:
          access_policy_id: AccessPolicyID is an existing access policy in this organization. Attaching one
              that is already attached returns it with 200.

          workspace_id: WorkspaceID limits an organization-wide user group's policy to one workspace.
              Omit it to apply the policy in every workspace the user group has access to. A
              workspace user group's policy always applies in the user group's workspace, so
              this must be omitted or match it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        return self._post(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/access-policies", user_group_id=user_group_id
            ),
            body=maybe_transform(
                {
                    "access_policy_id": access_policy_id,
                    "workspace_id": workspace_id,
                },
                access_policy_attach_params.AccessPolicyAttachParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserGroupAccessPolicy,
        )


class AsyncAccessPoliciesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAccessPoliciesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAccessPoliciesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAccessPoliciesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return AsyncAccessPoliciesResourceWithStreamingResponse(self)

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
    ) -> AsyncPaginator[UserGroupAccessPolicy, AsyncItemsCursorGetPagination[UserGroupAccessPolicy]]:
        """Lists the access policies attached to a user group.

        A page carries next_cursor,
        which is the value to send back as cursor for the next page, and null once the
        last page has been read. A cursor this endpoint did not issue for this user
        group starts again at the first page. An organization scoped user group needs
        organization:user-groups:read. A workspace scoped user group needs
        workspaces:user-groups:read in its workspace.

        Args:
          cursor: Where to resume, taken from the previous page

          page_size: Access policies per page

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        return self._get_api_list(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/access-policies", user_group_id=user_group_id
            ),
            page=AsyncItemsCursorGetPagination[UserGroupAccessPolicy],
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
                    access_policy_list_params.AccessPolicyListParams,
                ),
            ),
            model=UserGroupAccessPolicy,
        )

    async def delete(
        self,
        access_policy_id: str,
        *,
        user_group_id: str,
        workspace_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Detaches an access policy from a user group.

        A workspace scoped user group's
        policy is detached from its workspace. An organization-wide user group's policy
        is detached from the workspace_id given, or from every workspace the user group
        has access to when it is omitted. Returns 204 also when the policy was not
        attached. Needs the same permissions as attaching the policy.

        Args:
          workspace_id: Workspace the policy was attached in

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        if not access_policy_id:
            raise ValueError(f"Expected a non-empty value for `access_policy_id` but received {access_policy_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/access-policies/{access_policy_id}",
                user_group_id=user_group_id,
                access_policy_id=access_policy_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"workspace_id": workspace_id}, access_policy_delete_params.AccessPolicyDeleteParams
                ),
            ),
            cast_to=NoneType,
        )

    async def attach(
        self,
        user_group_id: str,
        *,
        access_policy_id: str,
        workspace_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserGroupAccessPolicy:
        """Attaches an existing access policy in the organization to a user group.

        A
        workspace scoped user group's policy applies in its workspace. An
        organization-wide user group's policy applies in the workspace_id given, or in
        every workspace the user group has access to when it is omitted. Returns 201
        when the policy is attached, or 200 when it was already attached. A workspace
        scoped user group needs workspaces:user-groups:manage-policies in its workspace.
        An organization scoped user group needs
        organization:user-groups:manage-policies, and for a policy in one workspace the
        caller must also be a member of that workspace.

        Args:
          access_policy_id: AccessPolicyID is an existing access policy in this organization. Attaching one
              that is already attached returns it with 200.

          workspace_id: WorkspaceID limits an organization-wide user group's policy to one workspace.
              Omit it to apply the policy in every workspace the user group has access to. A
              workspace user group's policy always applies in the user group's workspace, so
              this must be omitted or match it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not user_group_id:
            raise ValueError(f"Expected a non-empty value for `user_group_id` but received {user_group_id!r}")
        return await self._post(
            path_template(
                "/api/v1/platform/orgs/current/user-groups/{user_group_id}/access-policies", user_group_id=user_group_id
            ),
            body=await async_maybe_transform(
                {
                    "access_policy_id": access_policy_id,
                    "workspace_id": workspace_id,
                },
                access_policy_attach_params.AccessPolicyAttachParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserGroupAccessPolicy,
        )


class AccessPoliciesResourceWithRawResponse:
    def __init__(self, access_policies: AccessPoliciesResource) -> None:
        self._access_policies = access_policies

        self.list = to_raw_response_wrapper(
            access_policies.list,
        )
        self.delete = to_raw_response_wrapper(
            access_policies.delete,
        )
        self.attach = to_raw_response_wrapper(
            access_policies.attach,
        )


class AsyncAccessPoliciesResourceWithRawResponse:
    def __init__(self, access_policies: AsyncAccessPoliciesResource) -> None:
        self._access_policies = access_policies

        self.list = async_to_raw_response_wrapper(
            access_policies.list,
        )
        self.delete = async_to_raw_response_wrapper(
            access_policies.delete,
        )
        self.attach = async_to_raw_response_wrapper(
            access_policies.attach,
        )


class AccessPoliciesResourceWithStreamingResponse:
    def __init__(self, access_policies: AccessPoliciesResource) -> None:
        self._access_policies = access_policies

        self.list = to_streamed_response_wrapper(
            access_policies.list,
        )
        self.delete = to_streamed_response_wrapper(
            access_policies.delete,
        )
        self.attach = to_streamed_response_wrapper(
            access_policies.attach,
        )


class AsyncAccessPoliciesResourceWithStreamingResponse:
    def __init__(self, access_policies: AsyncAccessPoliciesResource) -> None:
        self._access_policies = access_policies

        self.list = async_to_streamed_response_wrapper(
            access_policies.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            access_policies.delete,
        )
        self.attach = async_to_streamed_response_wrapper(
            access_policies.attach,
        )
