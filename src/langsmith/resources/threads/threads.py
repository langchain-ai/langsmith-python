# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from datetime import datetime
from typing_extensions import Literal

from .share import (
    ShareResource,
    AsyncShareResource,
    ShareResourceWithRawResponse,
    AsyncShareResourceWithRawResponse,
    ShareResourceWithStreamingResponse,
    AsyncShareResourceWithStreamingResponse,
)
from ...types import thread_query_params, thread_stats_params, thread_list_traces_params, thread_aggregate_stats_params
from ..._httpx import httpx
from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, strip_not_given, async_maybe_transform
from ..._compat import cached_property
from .streaming import (
    StreamingResource,
    AsyncStreamingResource,
    StreamingResourceWithRawResponse,
    AsyncStreamingResourceWithRawResponse,
    StreamingResourceWithStreamingResponse,
    AsyncStreamingResourceWithStreamingResponse,
)
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...pagination import (
    SyncItemsCursorGetPagination,
    AsyncItemsCursorGetPagination,
    SyncItemsCursorPostPagination,
    AsyncItemsCursorPostPagination,
)
from ..._base_client import AsyncPaginator, make_request_options
from ...types.thread import Thread
from ...types.thread_stats import ThreadStats
from ...types.thread_trace import ThreadTrace
from ...types.thread_aggregate_stats_response import ThreadAggregateStatsResponse

__all__ = ["ThreadsResource", "AsyncThreadsResource"]


class ThreadsResource(SyncAPIResource):
    @cached_property
    def streaming(self) -> StreamingResource:
        return StreamingResource(self._client)

    @cached_property
    def share(self) -> ShareResource:
        return ShareResource(self._client)

    @cached_property
    def with_raw_response(self) -> ThreadsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return ThreadsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ThreadsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return ThreadsResourceWithStreamingResponse(self)

    def aggregate_stats(
        self,
        *,
        project_id: str,
        select: List[
            Literal[
                "THREAD_COUNT",
                "TRACE_COUNT",
                "TOTAL_TOKENS",
                "TOTAL_COST",
                "ERROR_RATE",
                "STREAMING_RATE",
                "LATENCY_P50",
                "LATENCY_P99",
                "MEDIAN_TOKENS",
                "FIRST_TOKEN_P50",
                "FIRST_TOKEN_P99",
                "PROMPT_TOKENS",
                "COMPLETION_TOKENS",
                "PROMPT_COST",
                "COMPLETION_COST",
                "PROMPT_TOKEN_DETAILS",
                "COMPLETION_TOKEN_DETAILS",
                "PROMPT_COST_DETAILS",
                "COMPLETION_COST_DETAILS",
                "THREAD_FEEDBACK_STATS",
            ]
        ],
        filter: str | Omit = omit,
        max_start_time: Union[str, datetime] | Omit = omit,
        min_start_time: Union[str, datetime] | Omit = omit,
        stride: thread_aggregate_stats_params.Stride | Omit = omit,
        thread_filter: str | Omit = omit,
        trace_filter: str | Omit = omit,
        tree_filter: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ThreadAggregateStatsResponse:
        """GET with body payload — no resources created.

        Returns aggregate statistics for
        threads in a tracing project. The response includes the thread counts, run
        counts, latency percentiles, rates, token totals, and cost totals requested in
        `select`. Set `stride` to return the statistics as a time series in `buckets`.

        Use `trace_filter` with v2 syntax. For example, `status:error` matches traces
        whose root run has an error.

        **Self-hosted LangSmith.** If your deployment uses the legacy query backend, use
        [legacy function-style filters](https://docs.langchain.com/langsmith/trace-query-syntax#filter-query-language)
        in the `filter` field. The equivalent filter is `eq(status, "error")`.

        Self-hosted deployments require LangSmith `v0.17` or later.

        Args:
          project_id: `project_id` is the tracing project UUID.

          select: `select` lists the aggregate statistics to compute and return. At least one
              value is required.

          filter: `filter` is a deprecated, unscoped LangSmith filter expression evaluated against
              trace root runs. Kept for compatibility with deployments that serve this
              endpoint via the legacy ClickHouse backend (no SmithDB query service
              configured); prefer `trace_filter`, `tree_filter`, or `thread_filter` otherwise,
              since those require SmithDB.

          max_start_time: `max_start_time` is the exclusive upper bound on thread activity (RFC3339
              date-time). Defaults to now (UTC) when omitted.

          min_start_time: `min_start_time` is the inclusive lower bound on thread activity (RFC3339
              date-time). Defaults to 1 day before now (UTC) when omitted.

          stride: `stride` returns the statistics as a time series in `buckets`. Each thread
              counts once, in the bucket containing the start of its most recent trace. Omit
              for a single aggregate over the whole window.

          thread_filter: `thread_filter` narrows eligible threads using a LangSmith filter expression
              evaluated against the complete thread summary.

          trace_filter: `trace_filter` narrows eligible threads to those containing a trace whose root
              run matches this LangSmith filter expression.

          tree_filter: `tree_filter` narrows eligible threads to those containing a matching run
              anywhere in a trace tree.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/v2/threads/stats",
            body=maybe_transform(
                {
                    "project_id": project_id,
                    "select": select,
                    "filter": filter,
                    "max_start_time": max_start_time,
                    "min_start_time": min_start_time,
                    "stride": stride,
                    "thread_filter": thread_filter,
                    "trace_filter": trace_filter,
                    "tree_filter": tree_filter,
                },
                thread_aggregate_stats_params.ThreadAggregateStatsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ThreadAggregateStatsResponse,
        )

    def list_traces(
        self,
        thread_id: str,
        *,
        project_id: str,
        cursor: str | Omit = omit,
        filter: str | Omit = omit,
        page_size: int | Omit = omit,
        selects: List[
            Literal[
                "THREAD_ID",
                "TRACE_ID",
                "OP",
                "PROMPT_TOKENS",
                "COMPLETION_TOKENS",
                "TOTAL_TOKENS",
                "START_TIME",
                "END_TIME",
                "LATENCY",
                "FIRST_TOKEN_TIME",
                "INPUTS_PREVIEW",
                "OUTPUTS_PREVIEW",
                "INPUTS",
                "OUTPUTS",
                "ERROR",
                "PROMPT_COST",
                "COMPLETION_COST",
                "TOTAL_COST",
                "PROMPT_TOKEN_DETAILS",
                "COMPLETION_TOKEN_DETAILS",
                "PROMPT_COST_DETAILS",
                "COMPLETION_COST_DETAILS",
                "NAME",
                "ERROR_PREVIEW",
                "TURN_NUMBER",
            ]
        ]
        | Omit = omit,
        trace_filter: str | Omit = omit,
        tree_filter: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncItemsCursorGetPagination[ThreadTrace]:
        """
        Retrieve all traces belonging to a specific thread within a project.

        Self-hosted deployments require LangSmith `v0.16` or later.

        Args:
          project_id: `project_id` is the tracing project UUID (required).

          cursor: `cursor` is the opaque string from a previous response's `next_cursor`. Omit on
              the first request; pass the returned cursor to fetch the next page.

          filter: `filter` narrows which traces are returned for this thread, using a LangSmith
              filter expression evaluated against each root trace run. For example:
              status:success or tags:production. See
              https://docs.langchain.com/langsmith/filter-traces#query-syntax for syntax.

          page_size: `page_size` is the maximum number of traces to return in this response. Defaults
              to 20 when omitted; must be between 1 and 100 inclusive when set.

          selects: `selects` lists which properties to include on each returned trace (repeatable
              query parameter). Accepts any value of the `ThreadTraceSelectField` enum.
              Properties not listed are omitted from each trace object; `trace_id` is always
              returned.

          trace_filter: `trace_filter` narrows traces by applying a LangSmith filter expression to each
              trace's root run.

          tree_filter: `tree_filter` narrows traces to those containing at least one run that matches
              the LangSmith filter expression.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not thread_id:
            raise ValueError(f"Expected a non-empty value for `thread_id` but received {thread_id!r}")
        return self._get_api_list(
            path_template("/api/v2/threads/{thread_id}/traces", thread_id=thread_id),
            page=SyncItemsCursorGetPagination[ThreadTrace],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "project_id": project_id,
                        "cursor": cursor,
                        "filter": filter,
                        "page_size": page_size,
                        "selects": selects,
                        "trace_filter": trace_filter,
                        "tree_filter": tree_filter,
                    },
                    thread_list_traces_params.ThreadListTracesParams,
                ),
            ),
            model=ThreadTrace,
        )

    def query(
        self,
        *,
        ai_search: str | Omit = omit,
        cursor: str | Omit = omit,
        filter: str | Omit = omit,
        max_start_time: Union[str, datetime] | Omit = omit,
        min_start_time: Union[str, datetime] | Omit = omit,
        page_size: int | Omit = omit,
        project_id: str | Omit = omit,
        sem_filter: str | Omit = omit,
        thread_filter: str | Omit = omit,
        trace_filter: str | Omit = omit,
        tree_filter: str | Omit = omit,
        accept: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncItemsCursorPostPagination[Thread]:
        """GET with body payload — no resources created.

        Returns the threads in a tracing
        project matching the query passed as the request payload. Results are filtered
        by the given time range and optional filters, with cursor-based pagination.

        Use `trace_filter` to require a matching trace in the thread. It evaluates
        root-run fields (for example, `status:error`) and supported trace-wide
        aggregates. For example, `total_tokens:>100` uses the token total for that
        trace, not just its root run. Use `tree_filter` (for example, `run_type:tool`)
        to require a matching run anywhere in the thread. These filters can match in
        different traces within the same thread. Use `thread_filter` for conditions on
        the complete thread summary, such as `turn_count:>2`. All supplied filters must
        match.

        **Self-hosted LangSmith.** If your deployment uses the legacy query backend, use
        [legacy function-style filters](https://docs.langchain.com/langsmith/trace-query-syntax#filter-query-language)
        in `filter` and omit `trace_filter`, `tree_filter`, and `thread_filter`. V2
        filters return HTTP 501 on these deployments.

        `ai_search` cannot be combined with `sem_filter`. With full AI search enabled,
        `ai_search` translates natural language into query filters and time bounds and
        cannot be combined with explicit filter expressions. Otherwise, `ai_search`
        retains legacy semantic-only behavior. Use `sem_filter` for semantic-only
        matching combined with structured filters. AI search requires organization
        consent. When semantic matching is needed, `Accept: text/event-stream` is
        required; requests without it return 406. AI search is unavailable on
        deployments that route queries to the v1 backend and returns 501 there.

        Self-hosted deployments require LangSmith `v0.16` or later.

        Args:
          ai_search: `ai_search` translates natural language into structured filters, semantic
              criteria and time bounds. Cannot be combined with sem_filter. With full AI
              search enabled, also cannot be combined with explicit filter expressions;
              otherwise retains legacy semantic-only behavior. Must contain nonempty text of
              at most 2000 UTF-8 bytes.

          cursor: `cursor` is the opaque string from a previous response's `next_cursor`. Omit on
              the first request; pass the returned cursor to fetch the next page.

          filter: `filter` narrows which threads are returned, using a LangSmith filter expression
              evaluated against each thread's root run. For example: tags:production or
              status:error. See
              https://docs.langchain.com/langsmith/filter-traces#query-syntax for syntax.

          max_start_time: `max_start_time` is the exclusive upper bound on thread activity (RFC3339
              date-time). Defaults to now (UTC) when omitted.

          min_start_time: `min_start_time` is the inclusive lower bound on thread activity (RFC3339
              date-time). Defaults to 1 day before now (UTC) when omitted.

          page_size: `page_size` is the maximum number of threads to return in this response.
              Defaults to 20 when omitted; must be between 1 and 100 inclusive when set. The
              response may contain fewer threads than `page_size` even when `next_cursor` is
              non-null.

          project_id: `project_id` is the tracing project UUID.

          sem_filter: SemFilter evaluates a plain-language criterion against trajectory messages,
              AND-ed with structured filters.

          thread_filter: `thread_filter` narrows results using a LangSmith filter expression evaluated
              against each complete thread summary. Self-hosted deployments require LangSmith
              v0.17 or later; unsupported deployments return 501. See
              https://docs.langchain.com/langsmith/filter-traces#query-syntax for syntax.

          trace_filter: `trace_filter` narrows results to threads containing at least one trace whose
              root run matches this LangSmith filter expression. Trace-level aggregate fields
              are evaluated using the complete trace summary. Self-hosted deployments require
              LangSmith v0.17 or later; unsupported deployments return 501. See
              https://docs.langchain.com/langsmith/filter-traces#query-syntax for syntax.

          tree_filter: `tree_filter` narrows results to threads containing at least one trace with a
              matching run anywhere in its run tree. Self-hosted deployments require LangSmith
              v0.17 or later; unsupported deployments return 501. See
              https://docs.langchain.com/langsmith/filter-traces#query-syntax for syntax.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Accept": accept}), **(extra_headers or {})}
        return self._get_api_list(
            "/api/v2/threads/query",
            page=SyncItemsCursorPostPagination[Thread],
            body=maybe_transform(
                {
                    "ai_search": ai_search,
                    "cursor": cursor,
                    "filter": filter,
                    "max_start_time": max_start_time,
                    "min_start_time": min_start_time,
                    "page_size": page_size,
                    "project_id": project_id,
                    "sem_filter": sem_filter,
                    "thread_filter": thread_filter,
                    "trace_filter": trace_filter,
                    "tree_filter": tree_filter,
                },
                thread_query_params.ThreadQueryParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            model=Thread,
            method="post",
        )

    def stats(
        self,
        thread_id: str,
        *,
        selects: List[
            Literal[
                "TURNS",
                "FIRST_START_TIME",
                "LAST_START_TIME",
                "LAST_END_TIME",
                "LATENCY_P50",
                "LATENCY_P99",
                "PROMPT_TOKENS",
                "PROMPT_COST",
                "COMPLETION_TOKENS",
                "COMPLETION_COST",
                "TOTAL_TOKENS",
                "TOTAL_COST",
                "PROMPT_TOKEN_DETAILS",
                "COMPLETION_TOKEN_DETAILS",
                "PROMPT_COST_DETAILS",
                "COMPLETION_COST_DETAILS",
                "FEEDBACK_STATS",
            ]
        ],
        session_id: str,
        filter: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ThreadStats:
        """
        Compute aggregate stats for a single thread (turn count, latency percentiles,
        token/cost sums, and detail breakdowns) within a project.

        Self-hosted deployments require LangSmith `v0.16` or later.

        Args:
          selects: `selects` lists which aggregate stats to compute and return (repeatable query
              parameter). At least one value is required. Accepts any value of
              `SingleThreadStatsSelectField`.

          session_id: `session_id` is the tracing project (session) UUID (required).

          filter: `filter` narrows which of the thread's traces are aggregated, using a LangSmith
              filter expression. For example: start_time:<"2025-01-01T00:00:00Z" or
              trace_id:"0190a1b2-c3d4-7ef0-a5b6-6ea3a82e9328". See
              https://docs.langchain.com/langsmith/filter-traces#query-syntax for syntax.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not thread_id:
            raise ValueError(f"Expected a non-empty value for `thread_id` but received {thread_id!r}")
        return self._get(
            path_template("/api/v2/threads/{thread_id}/stats", thread_id=thread_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "selects": selects,
                        "session_id": session_id,
                        "filter": filter,
                    },
                    thread_stats_params.ThreadStatsParams,
                ),
            ),
            cast_to=ThreadStats,
        )


class AsyncThreadsResource(AsyncAPIResource):
    @cached_property
    def streaming(self) -> AsyncStreamingResource:
        return AsyncStreamingResource(self._client)

    @cached_property
    def share(self) -> AsyncShareResource:
        return AsyncShareResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncThreadsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return AsyncThreadsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncThreadsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return AsyncThreadsResourceWithStreamingResponse(self)

    async def aggregate_stats(
        self,
        *,
        project_id: str,
        select: List[
            Literal[
                "THREAD_COUNT",
                "TRACE_COUNT",
                "TOTAL_TOKENS",
                "TOTAL_COST",
                "ERROR_RATE",
                "STREAMING_RATE",
                "LATENCY_P50",
                "LATENCY_P99",
                "MEDIAN_TOKENS",
                "FIRST_TOKEN_P50",
                "FIRST_TOKEN_P99",
                "PROMPT_TOKENS",
                "COMPLETION_TOKENS",
                "PROMPT_COST",
                "COMPLETION_COST",
                "PROMPT_TOKEN_DETAILS",
                "COMPLETION_TOKEN_DETAILS",
                "PROMPT_COST_DETAILS",
                "COMPLETION_COST_DETAILS",
                "THREAD_FEEDBACK_STATS",
            ]
        ],
        filter: str | Omit = omit,
        max_start_time: Union[str, datetime] | Omit = omit,
        min_start_time: Union[str, datetime] | Omit = omit,
        stride: thread_aggregate_stats_params.Stride | Omit = omit,
        thread_filter: str | Omit = omit,
        trace_filter: str | Omit = omit,
        tree_filter: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ThreadAggregateStatsResponse:
        """GET with body payload — no resources created.

        Returns aggregate statistics for
        threads in a tracing project. The response includes the thread counts, run
        counts, latency percentiles, rates, token totals, and cost totals requested in
        `select`. Set `stride` to return the statistics as a time series in `buckets`.

        Use `trace_filter` with v2 syntax. For example, `status:error` matches traces
        whose root run has an error.

        **Self-hosted LangSmith.** If your deployment uses the legacy query backend, use
        [legacy function-style filters](https://docs.langchain.com/langsmith/trace-query-syntax#filter-query-language)
        in the `filter` field. The equivalent filter is `eq(status, "error")`.

        Self-hosted deployments require LangSmith `v0.17` or later.

        Args:
          project_id: `project_id` is the tracing project UUID.

          select: `select` lists the aggregate statistics to compute and return. At least one
              value is required.

          filter: `filter` is a deprecated, unscoped LangSmith filter expression evaluated against
              trace root runs. Kept for compatibility with deployments that serve this
              endpoint via the legacy ClickHouse backend (no SmithDB query service
              configured); prefer `trace_filter`, `tree_filter`, or `thread_filter` otherwise,
              since those require SmithDB.

          max_start_time: `max_start_time` is the exclusive upper bound on thread activity (RFC3339
              date-time). Defaults to now (UTC) when omitted.

          min_start_time: `min_start_time` is the inclusive lower bound on thread activity (RFC3339
              date-time). Defaults to 1 day before now (UTC) when omitted.

          stride: `stride` returns the statistics as a time series in `buckets`. Each thread
              counts once, in the bucket containing the start of its most recent trace. Omit
              for a single aggregate over the whole window.

          thread_filter: `thread_filter` narrows eligible threads using a LangSmith filter expression
              evaluated against the complete thread summary.

          trace_filter: `trace_filter` narrows eligible threads to those containing a trace whose root
              run matches this LangSmith filter expression.

          tree_filter: `tree_filter` narrows eligible threads to those containing a matching run
              anywhere in a trace tree.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/v2/threads/stats",
            body=await async_maybe_transform(
                {
                    "project_id": project_id,
                    "select": select,
                    "filter": filter,
                    "max_start_time": max_start_time,
                    "min_start_time": min_start_time,
                    "stride": stride,
                    "thread_filter": thread_filter,
                    "trace_filter": trace_filter,
                    "tree_filter": tree_filter,
                },
                thread_aggregate_stats_params.ThreadAggregateStatsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ThreadAggregateStatsResponse,
        )

    def list_traces(
        self,
        thread_id: str,
        *,
        project_id: str,
        cursor: str | Omit = omit,
        filter: str | Omit = omit,
        page_size: int | Omit = omit,
        selects: List[
            Literal[
                "THREAD_ID",
                "TRACE_ID",
                "OP",
                "PROMPT_TOKENS",
                "COMPLETION_TOKENS",
                "TOTAL_TOKENS",
                "START_TIME",
                "END_TIME",
                "LATENCY",
                "FIRST_TOKEN_TIME",
                "INPUTS_PREVIEW",
                "OUTPUTS_PREVIEW",
                "INPUTS",
                "OUTPUTS",
                "ERROR",
                "PROMPT_COST",
                "COMPLETION_COST",
                "TOTAL_COST",
                "PROMPT_TOKEN_DETAILS",
                "COMPLETION_TOKEN_DETAILS",
                "PROMPT_COST_DETAILS",
                "COMPLETION_COST_DETAILS",
                "NAME",
                "ERROR_PREVIEW",
                "TURN_NUMBER",
            ]
        ]
        | Omit = omit,
        trace_filter: str | Omit = omit,
        tree_filter: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[ThreadTrace, AsyncItemsCursorGetPagination[ThreadTrace]]:
        """
        Retrieve all traces belonging to a specific thread within a project.

        Self-hosted deployments require LangSmith `v0.16` or later.

        Args:
          project_id: `project_id` is the tracing project UUID (required).

          cursor: `cursor` is the opaque string from a previous response's `next_cursor`. Omit on
              the first request; pass the returned cursor to fetch the next page.

          filter: `filter` narrows which traces are returned for this thread, using a LangSmith
              filter expression evaluated against each root trace run. For example:
              status:success or tags:production. See
              https://docs.langchain.com/langsmith/filter-traces#query-syntax for syntax.

          page_size: `page_size` is the maximum number of traces to return in this response. Defaults
              to 20 when omitted; must be between 1 and 100 inclusive when set.

          selects: `selects` lists which properties to include on each returned trace (repeatable
              query parameter). Accepts any value of the `ThreadTraceSelectField` enum.
              Properties not listed are omitted from each trace object; `trace_id` is always
              returned.

          trace_filter: `trace_filter` narrows traces by applying a LangSmith filter expression to each
              trace's root run.

          tree_filter: `tree_filter` narrows traces to those containing at least one run that matches
              the LangSmith filter expression.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not thread_id:
            raise ValueError(f"Expected a non-empty value for `thread_id` but received {thread_id!r}")
        return self._get_api_list(
            path_template("/api/v2/threads/{thread_id}/traces", thread_id=thread_id),
            page=AsyncItemsCursorGetPagination[ThreadTrace],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "project_id": project_id,
                        "cursor": cursor,
                        "filter": filter,
                        "page_size": page_size,
                        "selects": selects,
                        "trace_filter": trace_filter,
                        "tree_filter": tree_filter,
                    },
                    thread_list_traces_params.ThreadListTracesParams,
                ),
            ),
            model=ThreadTrace,
        )

    def query(
        self,
        *,
        ai_search: str | Omit = omit,
        cursor: str | Omit = omit,
        filter: str | Omit = omit,
        max_start_time: Union[str, datetime] | Omit = omit,
        min_start_time: Union[str, datetime] | Omit = omit,
        page_size: int | Omit = omit,
        project_id: str | Omit = omit,
        sem_filter: str | Omit = omit,
        thread_filter: str | Omit = omit,
        trace_filter: str | Omit = omit,
        tree_filter: str | Omit = omit,
        accept: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Thread, AsyncItemsCursorPostPagination[Thread]]:
        """GET with body payload — no resources created.

        Returns the threads in a tracing
        project matching the query passed as the request payload. Results are filtered
        by the given time range and optional filters, with cursor-based pagination.

        Use `trace_filter` to require a matching trace in the thread. It evaluates
        root-run fields (for example, `status:error`) and supported trace-wide
        aggregates. For example, `total_tokens:>100` uses the token total for that
        trace, not just its root run. Use `tree_filter` (for example, `run_type:tool`)
        to require a matching run anywhere in the thread. These filters can match in
        different traces within the same thread. Use `thread_filter` for conditions on
        the complete thread summary, such as `turn_count:>2`. All supplied filters must
        match.

        **Self-hosted LangSmith.** If your deployment uses the legacy query backend, use
        [legacy function-style filters](https://docs.langchain.com/langsmith/trace-query-syntax#filter-query-language)
        in `filter` and omit `trace_filter`, `tree_filter`, and `thread_filter`. V2
        filters return HTTP 501 on these deployments.

        `ai_search` cannot be combined with `sem_filter`. With full AI search enabled,
        `ai_search` translates natural language into query filters and time bounds and
        cannot be combined with explicit filter expressions. Otherwise, `ai_search`
        retains legacy semantic-only behavior. Use `sem_filter` for semantic-only
        matching combined with structured filters. AI search requires organization
        consent. When semantic matching is needed, `Accept: text/event-stream` is
        required; requests without it return 406. AI search is unavailable on
        deployments that route queries to the v1 backend and returns 501 there.

        Self-hosted deployments require LangSmith `v0.16` or later.

        Args:
          ai_search: `ai_search` translates natural language into structured filters, semantic
              criteria and time bounds. Cannot be combined with sem_filter. With full AI
              search enabled, also cannot be combined with explicit filter expressions;
              otherwise retains legacy semantic-only behavior. Must contain nonempty text of
              at most 2000 UTF-8 bytes.

          cursor: `cursor` is the opaque string from a previous response's `next_cursor`. Omit on
              the first request; pass the returned cursor to fetch the next page.

          filter: `filter` narrows which threads are returned, using a LangSmith filter expression
              evaluated against each thread's root run. For example: tags:production or
              status:error. See
              https://docs.langchain.com/langsmith/filter-traces#query-syntax for syntax.

          max_start_time: `max_start_time` is the exclusive upper bound on thread activity (RFC3339
              date-time). Defaults to now (UTC) when omitted.

          min_start_time: `min_start_time` is the inclusive lower bound on thread activity (RFC3339
              date-time). Defaults to 1 day before now (UTC) when omitted.

          page_size: `page_size` is the maximum number of threads to return in this response.
              Defaults to 20 when omitted; must be between 1 and 100 inclusive when set. The
              response may contain fewer threads than `page_size` even when `next_cursor` is
              non-null.

          project_id: `project_id` is the tracing project UUID.

          sem_filter: SemFilter evaluates a plain-language criterion against trajectory messages,
              AND-ed with structured filters.

          thread_filter: `thread_filter` narrows results using a LangSmith filter expression evaluated
              against each complete thread summary. Self-hosted deployments require LangSmith
              v0.17 or later; unsupported deployments return 501. See
              https://docs.langchain.com/langsmith/filter-traces#query-syntax for syntax.

          trace_filter: `trace_filter` narrows results to threads containing at least one trace whose
              root run matches this LangSmith filter expression. Trace-level aggregate fields
              are evaluated using the complete trace summary. Self-hosted deployments require
              LangSmith v0.17 or later; unsupported deployments return 501. See
              https://docs.langchain.com/langsmith/filter-traces#query-syntax for syntax.

          tree_filter: `tree_filter` narrows results to threads containing at least one trace with a
              matching run anywhere in its run tree. Self-hosted deployments require LangSmith
              v0.17 or later; unsupported deployments return 501. See
              https://docs.langchain.com/langsmith/filter-traces#query-syntax for syntax.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Accept": accept}), **(extra_headers or {})}
        return self._get_api_list(
            "/api/v2/threads/query",
            page=AsyncItemsCursorPostPagination[Thread],
            body=maybe_transform(
                {
                    "ai_search": ai_search,
                    "cursor": cursor,
                    "filter": filter,
                    "max_start_time": max_start_time,
                    "min_start_time": min_start_time,
                    "page_size": page_size,
                    "project_id": project_id,
                    "sem_filter": sem_filter,
                    "thread_filter": thread_filter,
                    "trace_filter": trace_filter,
                    "tree_filter": tree_filter,
                },
                thread_query_params.ThreadQueryParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            model=Thread,
            method="post",
        )

    async def stats(
        self,
        thread_id: str,
        *,
        selects: List[
            Literal[
                "TURNS",
                "FIRST_START_TIME",
                "LAST_START_TIME",
                "LAST_END_TIME",
                "LATENCY_P50",
                "LATENCY_P99",
                "PROMPT_TOKENS",
                "PROMPT_COST",
                "COMPLETION_TOKENS",
                "COMPLETION_COST",
                "TOTAL_TOKENS",
                "TOTAL_COST",
                "PROMPT_TOKEN_DETAILS",
                "COMPLETION_TOKEN_DETAILS",
                "PROMPT_COST_DETAILS",
                "COMPLETION_COST_DETAILS",
                "FEEDBACK_STATS",
            ]
        ],
        session_id: str,
        filter: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ThreadStats:
        """
        Compute aggregate stats for a single thread (turn count, latency percentiles,
        token/cost sums, and detail breakdowns) within a project.

        Self-hosted deployments require LangSmith `v0.16` or later.

        Args:
          selects: `selects` lists which aggregate stats to compute and return (repeatable query
              parameter). At least one value is required. Accepts any value of
              `SingleThreadStatsSelectField`.

          session_id: `session_id` is the tracing project (session) UUID (required).

          filter: `filter` narrows which of the thread's traces are aggregated, using a LangSmith
              filter expression. For example: start_time:<"2025-01-01T00:00:00Z" or
              trace_id:"0190a1b2-c3d4-7ef0-a5b6-6ea3a82e9328". See
              https://docs.langchain.com/langsmith/filter-traces#query-syntax for syntax.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not thread_id:
            raise ValueError(f"Expected a non-empty value for `thread_id` but received {thread_id!r}")
        return await self._get(
            path_template("/api/v2/threads/{thread_id}/stats", thread_id=thread_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "selects": selects,
                        "session_id": session_id,
                        "filter": filter,
                    },
                    thread_stats_params.ThreadStatsParams,
                ),
            ),
            cast_to=ThreadStats,
        )


class ThreadsResourceWithRawResponse:
    def __init__(self, threads: ThreadsResource) -> None:
        self._threads = threads

        self.aggregate_stats = to_raw_response_wrapper(
            threads.aggregate_stats,
        )
        self.list_traces = to_raw_response_wrapper(
            threads.list_traces,
        )
        self.query = to_raw_response_wrapper(
            threads.query,
        )
        self.stats = to_raw_response_wrapper(
            threads.stats,
        )

    @cached_property
    def streaming(self) -> StreamingResourceWithRawResponse:
        return StreamingResourceWithRawResponse(self._threads.streaming)

    @cached_property
    def share(self) -> ShareResourceWithRawResponse:
        return ShareResourceWithRawResponse(self._threads.share)


class AsyncThreadsResourceWithRawResponse:
    def __init__(self, threads: AsyncThreadsResource) -> None:
        self._threads = threads

        self.aggregate_stats = async_to_raw_response_wrapper(
            threads.aggregate_stats,
        )
        self.list_traces = async_to_raw_response_wrapper(
            threads.list_traces,
        )
        self.query = async_to_raw_response_wrapper(
            threads.query,
        )
        self.stats = async_to_raw_response_wrapper(
            threads.stats,
        )

    @cached_property
    def streaming(self) -> AsyncStreamingResourceWithRawResponse:
        return AsyncStreamingResourceWithRawResponse(self._threads.streaming)

    @cached_property
    def share(self) -> AsyncShareResourceWithRawResponse:
        return AsyncShareResourceWithRawResponse(self._threads.share)


class ThreadsResourceWithStreamingResponse:
    def __init__(self, threads: ThreadsResource) -> None:
        self._threads = threads

        self.aggregate_stats = to_streamed_response_wrapper(
            threads.aggregate_stats,
        )
        self.list_traces = to_streamed_response_wrapper(
            threads.list_traces,
        )
        self.query = to_streamed_response_wrapper(
            threads.query,
        )
        self.stats = to_streamed_response_wrapper(
            threads.stats,
        )

    @cached_property
    def streaming(self) -> StreamingResourceWithStreamingResponse:
        return StreamingResourceWithStreamingResponse(self._threads.streaming)

    @cached_property
    def share(self) -> ShareResourceWithStreamingResponse:
        return ShareResourceWithStreamingResponse(self._threads.share)


class AsyncThreadsResourceWithStreamingResponse:
    def __init__(self, threads: AsyncThreadsResource) -> None:
        self._threads = threads

        self.aggregate_stats = async_to_streamed_response_wrapper(
            threads.aggregate_stats,
        )
        self.list_traces = async_to_streamed_response_wrapper(
            threads.list_traces,
        )
        self.query = async_to_streamed_response_wrapper(
            threads.query,
        )
        self.stats = async_to_streamed_response_wrapper(
            threads.stats,
        )

    @cached_property
    def streaming(self) -> AsyncStreamingResourceWithStreamingResponse:
        return AsyncStreamingResourceWithStreamingResponse(self._threads.streaming)

    @cached_property
    def share(self) -> AsyncShareResourceWithStreamingResponse:
        return AsyncShareResourceWithStreamingResponse(self._threads.share)
