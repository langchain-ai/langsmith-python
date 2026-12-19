# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

from ..._httpx import httpx
from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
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
from ...types.fleet import agent_list_params, agent_retrieve_params
from ..._base_client import AsyncPaginator, make_request_options
from ...types.fleet.agent_list_response import AgentListResponse
from ...types.fleet.agent_retrieve_response import AgentRetrieveResponse

__all__ = ["AgentsResource", "AsyncAgentsResource"]


class AgentsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AgentsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return AgentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AgentsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return AgentsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        agent_id: str,
        *,
        include: Literal["owner", "files"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentRetrieveResponse:
        """
        Returns the specified agent: its metadata (name, description, permissions,
        runtime, extras) plus the parsed file tree (system prompt, tools, subagents,
        skills) at the latest commit. Pass `include=owner` to resolve `owner_id` into an
        `owner` object, and/or `include=files` to also receive the raw file map. For
        agents shared from another workspace, the response is read-only and contains
        only files stored directly in the home workspace's agent repository, not linked
        files.

        Responses include `system_prompt` and `instructions` with the same value;
        `instructions` is deprecated.

        Args:
          include: Comma-separated relations to hydrate: `owner` (resolve `owner_id` into an
              `owner` object) and/or `files` (raw file map). Omitted by default. The legacy
              `include_files=true` boolean is a deprecated alias for `include=files`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._get(
            path_template("/v1/fleet/agents/{agent_id}", agent_id=agent_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"include": include}, agent_retrieve_params.AgentRetrieveParams),
            ),
            cast_to=AgentRetrieveResponse,
        )

    def list(
        self,
        *,
        id: SequenceNotStr[str] | Omit = omit,
        audience: Literal["user", "tenant", "workspace_admin"] | Omit = omit,
        cursor: str | Omit = omit,
        include: Literal["owner"] | Omit = omit,
        is_archived: bool | Omit = omit,
        name: str | Omit = omit,
        page_size: int | Omit = omit,
        sort_by: Literal["created_at", "updated_at", "name"] | Omit = omit,
        sort_order: Literal["asc", "desc"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncItemsCursorGetPagination[AgentListResponse]:
        """Returns the agents the authenticated user has access to.

        The default
        `audience=user` view returns the agents the caller owns plus any agents that
        have been directly shared with the caller via `permissions.shared_users`. With
        per-resource grants enabled, this view also includes available agents shared
        from other workspaces in the same organization; these appear with
        `access_level=read`. The alternate `audience=tenant` view returns only the
        workspace-shared agents (those whose `permissions.visibility` is `tenant`). The
        `audience=workspace_admin` view returns every agent in the workspace, including
        private agents the caller can't otherwise see. It requires `fleet-agents:read`
        and `workspaces:resources:read-metadata`. This access is audited. System-created
        defaults are always excluded.

        Each item carries two caller-relative fields that describe the authenticated
        user's relationship to that agent:

        - `is_owner` — `true` if the caller is the agent's owner.
        - `access_level` — one of `read`, `run`, or `write`. Owners get `write`. Direct
          shares get the level matching the `shared_users` list they appear in.
          Tenant-shared rows get the agent's `tenant_access_level`. The maximum
          applicable level always wins. Empty in the `audience=workspace_admin` view
          when the caller has no access to the agent.

        Results are cursor-paginated. Pass the `cursor` value from the previous response
        to fetch the next page; `next_cursor` is omitted when no further pages exist.

        Known limit: a list returns at most 500 agents across all pages and scans at
        most 5,000 agents in the workspace to find them. Agents past those limits are
        not returned, even when the caller has access to them. Narrow the list with
        `name` or `id`. Cross-workspace discovery is best effort and checks at most
        5,000 shared agents for list details.

        Args:
          id: Return only these agents (up to 100). Repeat the parameter for each id. Unless
              `surface` or `is_archived` is also set, agents on every surface and in either
              archive state are returned.

          audience: Scope of agents to return. `user` (default) returns owned + directly-shared.
              `tenant` returns workspace-shared only. `workspace_admin` returns every agent in
              the workspace and requires `workspaces:resources:read-metadata` in addition to
              `fleet-agents:read`.

          cursor: Opaque pagination cursor returned by the previous list call.

          include: Comma-separated relations to hydrate. `owner` resolves each item's `owner_id`
              into an `owner` object. Omitted by default to avoid overfetching. `files` is not
              available on the list endpoint.

          is_archived: Return only archived agents when `true`. Archived agents are excluded by
              default.

          name: Case-insensitive substring filter on the agent name.

          page_size: Items per page (1-100). Default 20.

          sort_by: Field to sort by.

          sort_order: Sort direction.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/fleet/agents",
            page=SyncItemsCursorGetPagination[AgentListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "id": id,
                        "audience": audience,
                        "cursor": cursor,
                        "include": include,
                        "is_archived": is_archived,
                        "name": name,
                        "page_size": page_size,
                        "sort_by": sort_by,
                        "sort_order": sort_order,
                    },
                    agent_list_params.AgentListParams,
                ),
            ),
            model=AgentListResponse,
        )


class AsyncAgentsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAgentsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAgentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAgentsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return AsyncAgentsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        agent_id: str,
        *,
        include: Literal["owner", "files"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentRetrieveResponse:
        """
        Returns the specified agent: its metadata (name, description, permissions,
        runtime, extras) plus the parsed file tree (system prompt, tools, subagents,
        skills) at the latest commit. Pass `include=owner` to resolve `owner_id` into an
        `owner` object, and/or `include=files` to also receive the raw file map. For
        agents shared from another workspace, the response is read-only and contains
        only files stored directly in the home workspace's agent repository, not linked
        files.

        Responses include `system_prompt` and `instructions` with the same value;
        `instructions` is deprecated.

        Args:
          include: Comma-separated relations to hydrate: `owner` (resolve `owner_id` into an
              `owner` object) and/or `files` (raw file map). Omitted by default. The legacy
              `include_files=true` boolean is a deprecated alias for `include=files`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return await self._get(
            path_template("/v1/fleet/agents/{agent_id}", agent_id=agent_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"include": include}, agent_retrieve_params.AgentRetrieveParams),
            ),
            cast_to=AgentRetrieveResponse,
        )

    def list(
        self,
        *,
        id: SequenceNotStr[str] | Omit = omit,
        audience: Literal["user", "tenant", "workspace_admin"] | Omit = omit,
        cursor: str | Omit = omit,
        include: Literal["owner"] | Omit = omit,
        is_archived: bool | Omit = omit,
        name: str | Omit = omit,
        page_size: int | Omit = omit,
        sort_by: Literal["created_at", "updated_at", "name"] | Omit = omit,
        sort_order: Literal["asc", "desc"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[AgentListResponse, AsyncItemsCursorGetPagination[AgentListResponse]]:
        """Returns the agents the authenticated user has access to.

        The default
        `audience=user` view returns the agents the caller owns plus any agents that
        have been directly shared with the caller via `permissions.shared_users`. With
        per-resource grants enabled, this view also includes available agents shared
        from other workspaces in the same organization; these appear with
        `access_level=read`. The alternate `audience=tenant` view returns only the
        workspace-shared agents (those whose `permissions.visibility` is `tenant`). The
        `audience=workspace_admin` view returns every agent in the workspace, including
        private agents the caller can't otherwise see. It requires `fleet-agents:read`
        and `workspaces:resources:read-metadata`. This access is audited. System-created
        defaults are always excluded.

        Each item carries two caller-relative fields that describe the authenticated
        user's relationship to that agent:

        - `is_owner` — `true` if the caller is the agent's owner.
        - `access_level` — one of `read`, `run`, or `write`. Owners get `write`. Direct
          shares get the level matching the `shared_users` list they appear in.
          Tenant-shared rows get the agent's `tenant_access_level`. The maximum
          applicable level always wins. Empty in the `audience=workspace_admin` view
          when the caller has no access to the agent.

        Results are cursor-paginated. Pass the `cursor` value from the previous response
        to fetch the next page; `next_cursor` is omitted when no further pages exist.

        Known limit: a list returns at most 500 agents across all pages and scans at
        most 5,000 agents in the workspace to find them. Agents past those limits are
        not returned, even when the caller has access to them. Narrow the list with
        `name` or `id`. Cross-workspace discovery is best effort and checks at most
        5,000 shared agents for list details.

        Args:
          id: Return only these agents (up to 100). Repeat the parameter for each id. Unless
              `surface` or `is_archived` is also set, agents on every surface and in either
              archive state are returned.

          audience: Scope of agents to return. `user` (default) returns owned + directly-shared.
              `tenant` returns workspace-shared only. `workspace_admin` returns every agent in
              the workspace and requires `workspaces:resources:read-metadata` in addition to
              `fleet-agents:read`.

          cursor: Opaque pagination cursor returned by the previous list call.

          include: Comma-separated relations to hydrate. `owner` resolves each item's `owner_id`
              into an `owner` object. Omitted by default to avoid overfetching. `files` is not
              available on the list endpoint.

          is_archived: Return only archived agents when `true`. Archived agents are excluded by
              default.

          name: Case-insensitive substring filter on the agent name.

          page_size: Items per page (1-100). Default 20.

          sort_by: Field to sort by.

          sort_order: Sort direction.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/fleet/agents",
            page=AsyncItemsCursorGetPagination[AgentListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "id": id,
                        "audience": audience,
                        "cursor": cursor,
                        "include": include,
                        "is_archived": is_archived,
                        "name": name,
                        "page_size": page_size,
                        "sort_by": sort_by,
                        "sort_order": sort_order,
                    },
                    agent_list_params.AgentListParams,
                ),
            ),
            model=AgentListResponse,
        )


class AgentsResourceWithRawResponse:
    def __init__(self, agents: AgentsResource) -> None:
        self._agents = agents

        self.retrieve = to_raw_response_wrapper(
            agents.retrieve,
        )
        self.list = to_raw_response_wrapper(
            agents.list,
        )


class AsyncAgentsResourceWithRawResponse:
    def __init__(self, agents: AsyncAgentsResource) -> None:
        self._agents = agents

        self.retrieve = async_to_raw_response_wrapper(
            agents.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            agents.list,
        )


class AgentsResourceWithStreamingResponse:
    def __init__(self, agents: AgentsResource) -> None:
        self._agents = agents

        self.retrieve = to_streamed_response_wrapper(
            agents.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            agents.list,
        )


class AsyncAgentsResourceWithStreamingResponse:
    def __init__(self, agents: AsyncAgentsResource) -> None:
        self._agents = agents

        self.retrieve = async_to_streamed_response_wrapper(
            agents.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            agents.list,
        )
