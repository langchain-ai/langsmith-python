# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ..types import sql_query_params
from .._httpx import httpx
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.sql_query_response import SqlQueryResponse

__all__ = ["SqlResource", "AsyncSqlResource"]


class SqlResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> SqlResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return SqlResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SqlResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return SqlResourceWithStreamingResponse(self)

    def query(
        self,
        *,
        project_ids: SequenceNotStr[str],
        query: str,
        schema_only: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SqlQueryResponse:
        """GET with body payload — no resources created.

        Returns the rows matching the
        read-only SQL query passed as the request payload, limited to the given tracing
        projects. Results are limited to a configured number of rows, 1000 by default.

        **Beta:** This endpoint is in active development and may change without notice.

        Args:
          project_ids: ProjectIDs are the tracing projects the query can read.

          query: Query is a single read-only SQL statement in PostgreSQL-style syntax. Queries
              over runs need a `start_time` lower bound. Read JSON fields such as metadata
              with `->` and `->>`, e.g. `metadata->>'key'`; `->>` also reads JSON stored as
              text, e.g. `(outputs->>'content')->>'status'`. Count conditionally with
              `count(*) FILTER (WHERE ...)`. inputs, outputs and error can be selected but not
              used in conditions; match text in them with `SEARCH(column, 'text')` in `WHERE`.

          schema_only: Return the query's column names and types with zero result rows.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v2/sql/query",
            body=maybe_transform(
                {
                    "project_ids": project_ids,
                    "query": query,
                },
                sql_query_params.SqlQueryParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"schema_only": schema_only}, sql_query_params.SqlQueryParams),
            ),
            cast_to=SqlQueryResponse,
        )


class AsyncSqlResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncSqlResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSqlResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSqlResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return AsyncSqlResourceWithStreamingResponse(self)

    async def query(
        self,
        *,
        project_ids: SequenceNotStr[str],
        query: str,
        schema_only: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SqlQueryResponse:
        """GET with body payload — no resources created.

        Returns the rows matching the
        read-only SQL query passed as the request payload, limited to the given tracing
        projects. Results are limited to a configured number of rows, 1000 by default.

        **Beta:** This endpoint is in active development and may change without notice.

        Args:
          project_ids: ProjectIDs are the tracing projects the query can read.

          query: Query is a single read-only SQL statement in PostgreSQL-style syntax. Queries
              over runs need a `start_time` lower bound. Read JSON fields such as metadata
              with `->` and `->>`, e.g. `metadata->>'key'`; `->>` also reads JSON stored as
              text, e.g. `(outputs->>'content')->>'status'`. Count conditionally with
              `count(*) FILTER (WHERE ...)`. inputs, outputs and error can be selected but not
              used in conditions; match text in them with `SEARCH(column, 'text')` in `WHERE`.

          schema_only: Return the query's column names and types with zero result rows.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v2/sql/query",
            body=await async_maybe_transform(
                {
                    "project_ids": project_ids,
                    "query": query,
                },
                sql_query_params.SqlQueryParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"schema_only": schema_only}, sql_query_params.SqlQueryParams),
            ),
            cast_to=SqlQueryResponse,
        )


class SqlResourceWithRawResponse:
    def __init__(self, sql: SqlResource) -> None:
        self._sql = sql

        self.query = to_raw_response_wrapper(
            sql.query,
        )


class AsyncSqlResourceWithRawResponse:
    def __init__(self, sql: AsyncSqlResource) -> None:
        self._sql = sql

        self.query = async_to_raw_response_wrapper(
            sql.query,
        )


class SqlResourceWithStreamingResponse:
    def __init__(self, sql: SqlResource) -> None:
        self._sql = sql

        self.query = to_streamed_response_wrapper(
            sql.query,
        )


class AsyncSqlResourceWithStreamingResponse:
    def __init__(self, sql: AsyncSqlResource) -> None:
        self._sql = sql

        self.query = async_to_streamed_response_wrapper(
            sql.query,
        )
