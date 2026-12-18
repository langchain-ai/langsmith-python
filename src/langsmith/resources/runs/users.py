# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime

from ..._httpx import httpx
from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...types.runs import user_query_params
from ..._base_client import make_request_options
from ...types.runs.user_query_response import UserQueryResponse

__all__ = ["UsersResource", "AsyncUsersResource"]


class UsersResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> UsersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return UsersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> UsersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return UsersResourceWithStreamingResponse(self)

    def query(
        self,
        *,
        project_id: str,
        cursor: str | Omit = omit,
        filter: str | Omit = omit,
        max_start_time: Union[str, datetime] | Omit = omit,
        min_start_time: Union[str, datetime] | Omit = omit,
        page_size: int | Omit = omit,
        stats_wait_ms: int | Omit = omit,
        trace_filter: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserQueryResponse:
        """GET with body payload — no resources created.

        Returns users ordered by their
        most recent matching finished root run, with cursor pagination. Costs and token
        usage aggregate the window's runs that carry the user's metadata.user_id. The
        activity window defaults to seven days and must not exceed 31 days. Continuation
        keeps a fixed activity window but does not provide a snapshot; concurrent
        activity changes can cause skipped or repeated users. Users whose statistics are
        not yet available have stats_status=pending and null trace_count and
        error_count. Query again with the same project_id, filters, min_start_time and
        max_start_time (set max_start_time explicitly, because it otherwise defaults to
        the current time) to retrieve statistics; stats_status=ready means statistics
        were returned, but they may still lag recent activity. Other unavailable metrics
        are omitted. Backend query failures still return an error.

        Args:
          project_id: ID of the tracing project whose users to query.

          cursor: Opaque cursor from a previous response's next_cursor; omit for the first page.
              The activity window stays fixed, but activity that changes between pages can
              cause skipped or repeated users. Maximum encoded length is 65536 bytes.

          filter: LangSmith filter expression evaluated against each finished root run; only
              matching root runs count toward a user, and users with no matching root run are
              not returned. For example: status:error. See
              https://docs.langchain.com/langsmith/filter-traces#query-syntax for syntax.

          max_start_time: Exclusive upper bound on root run start time, in RFC 3339 format. Defaults to
              the current time on the first page; continuation pages keep the original window.

          min_start_time: Inclusive lower bound on root run start time, in RFC 3339 format. Defaults to
              seven days before max_start_time. The window must not exceed 31 days.

          page_size: Number of users per page, from 1 to 100. Defaults to 20. Changing it between
              pages keeps the cursor's position and activity window.

          stats_wait_ms: Milliseconds to wait for user statistics, from 1 to 60000. When the limit
              passes, users are returned with stats_status=pending and null statistics. To get
              them, query again with the same project_id, filters, min_start_time and
              max_start_time; set max_start_time explicitly, because it otherwise defaults to
              the current time and the window moves. Omit to wait for statistics until the
              request deadline.

          trace_filter: LangSmith filter expression that restricts the traces used to find users and
              compute their statistics. Project and trace access restrictions always apply.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/v2/runs/users/query",
            body=maybe_transform(
                {
                    "project_id": project_id,
                    "cursor": cursor,
                    "filter": filter,
                    "max_start_time": max_start_time,
                    "min_start_time": min_start_time,
                    "page_size": page_size,
                    "stats_wait_ms": stats_wait_ms,
                    "trace_filter": trace_filter,
                },
                user_query_params.UserQueryParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserQueryResponse,
        )


class AsyncUsersResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncUsersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return AsyncUsersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncUsersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return AsyncUsersResourceWithStreamingResponse(self)

    async def query(
        self,
        *,
        project_id: str,
        cursor: str | Omit = omit,
        filter: str | Omit = omit,
        max_start_time: Union[str, datetime] | Omit = omit,
        min_start_time: Union[str, datetime] | Omit = omit,
        page_size: int | Omit = omit,
        stats_wait_ms: int | Omit = omit,
        trace_filter: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UserQueryResponse:
        """GET with body payload — no resources created.

        Returns users ordered by their
        most recent matching finished root run, with cursor pagination. Costs and token
        usage aggregate the window's runs that carry the user's metadata.user_id. The
        activity window defaults to seven days and must not exceed 31 days. Continuation
        keeps a fixed activity window but does not provide a snapshot; concurrent
        activity changes can cause skipped or repeated users. Users whose statistics are
        not yet available have stats_status=pending and null trace_count and
        error_count. Query again with the same project_id, filters, min_start_time and
        max_start_time (set max_start_time explicitly, because it otherwise defaults to
        the current time) to retrieve statistics; stats_status=ready means statistics
        were returned, but they may still lag recent activity. Other unavailable metrics
        are omitted. Backend query failures still return an error.

        Args:
          project_id: ID of the tracing project whose users to query.

          cursor: Opaque cursor from a previous response's next_cursor; omit for the first page.
              The activity window stays fixed, but activity that changes between pages can
              cause skipped or repeated users. Maximum encoded length is 65536 bytes.

          filter: LangSmith filter expression evaluated against each finished root run; only
              matching root runs count toward a user, and users with no matching root run are
              not returned. For example: status:error. See
              https://docs.langchain.com/langsmith/filter-traces#query-syntax for syntax.

          max_start_time: Exclusive upper bound on root run start time, in RFC 3339 format. Defaults to
              the current time on the first page; continuation pages keep the original window.

          min_start_time: Inclusive lower bound on root run start time, in RFC 3339 format. Defaults to
              seven days before max_start_time. The window must not exceed 31 days.

          page_size: Number of users per page, from 1 to 100. Defaults to 20. Changing it between
              pages keeps the cursor's position and activity window.

          stats_wait_ms: Milliseconds to wait for user statistics, from 1 to 60000. When the limit
              passes, users are returned with stats_status=pending and null statistics. To get
              them, query again with the same project_id, filters, min_start_time and
              max_start_time; set max_start_time explicitly, because it otherwise defaults to
              the current time and the window moves. Omit to wait for statistics until the
              request deadline.

          trace_filter: LangSmith filter expression that restricts the traces used to find users and
              compute their statistics. Project and trace access restrictions always apply.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/v2/runs/users/query",
            body=await async_maybe_transform(
                {
                    "project_id": project_id,
                    "cursor": cursor,
                    "filter": filter,
                    "max_start_time": max_start_time,
                    "min_start_time": min_start_time,
                    "page_size": page_size,
                    "stats_wait_ms": stats_wait_ms,
                    "trace_filter": trace_filter,
                },
                user_query_params.UserQueryParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UserQueryResponse,
        )


class UsersResourceWithRawResponse:
    def __init__(self, users: UsersResource) -> None:
        self._users = users

        self.query = to_raw_response_wrapper(
            users.query,
        )


class AsyncUsersResourceWithRawResponse:
    def __init__(self, users: AsyncUsersResource) -> None:
        self._users = users

        self.query = async_to_raw_response_wrapper(
            users.query,
        )


class UsersResourceWithStreamingResponse:
    def __init__(self, users: UsersResource) -> None:
        self._users = users

        self.query = to_streamed_response_wrapper(
            users.query,
        )


class AsyncUsersResourceWithStreamingResponse:
    def __init__(self, users: AsyncUsersResource) -> None:
        self._users = users

        self.query = async_to_streamed_response_wrapper(
            users.query,
        )
