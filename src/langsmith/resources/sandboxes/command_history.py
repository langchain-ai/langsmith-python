# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ..._httpx import httpx
from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.sandboxes import command_history_query_params, command_history_retrieve_output_params
from ...types.sandboxes.command_history import CommandHistory
from ...types.sandboxes.command_history_query_response import CommandHistoryQueryResponse
from ...types.sandboxes.command_history_retrieve_output_response import CommandHistoryRetrieveOutputResponse

__all__ = ["CommandHistoryResource", "AsyncCommandHistoryResource"]


class CommandHistoryResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> CommandHistoryResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return CommandHistoryResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CommandHistoryResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return CommandHistoryResourceWithStreamingResponse(self)

    def retrieve(
        self,
        command_id: str,
        *,
        sandbox_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommandHistory:
        """
        Beta: these log reads may change in incompatible ways before general
        availability. Return metadata for one retained Execute API command. History
        remains readable while the sandbox is stopped. Access requires the sandbox
        creator or sandboxes:exec. Capture and retention may be incomplete; UNKNOWN
        status has no known exit result.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        if not command_id:
            raise ValueError(f"Expected a non-empty value for `command_id` but received {command_id!r}")
        return self._get(
            path_template(
                "/api/v2/sandboxes/{sandbox_id}/commands/{command_id}", sandbox_id=sandbox_id, command_id=command_id
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommandHistory,
        )

    def query(
        self,
        sandbox_id: str,
        *,
        cursor: str | Omit = omit,
        filters: command_history_query_params.Filters | Omit = omit,
        page_size: int | Omit = omit,
        since: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommandHistoryQueryResponse:
        """GET with body payload — no resources created.

        Returns the commands matching the
        query passed as the request payload: retained Execute API commands, newest
        first. Beta: these log reads may change in incompatible ways before general
        availability. A cursor continues the first page's listing; even a short or empty
        page may return next_cursor. Continue until next_cursor is null. cursor and
        since are mutually exclusive. Every response carries a tail_cursor; a request
        with since set to it returns the commands that started or changed since, with
        tail_overflow when more changed than page_size; reload the first page when
        tail_overflow is true. History remains readable while the sandbox is stopped.
        Access requires the sandbox creator or sandboxes:exec. Capture and retention may
        be incomplete; UNKNOWN status has no known exit result.

        Args:
          page_size: Maximum commands per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        return self._post(
            path_template("/api/v2/sandboxes/{sandbox_id}/commands/query", sandbox_id=sandbox_id),
            body=maybe_transform(
                {
                    "cursor": cursor,
                    "filters": filters,
                    "page_size": page_size,
                    "since": since,
                },
                command_history_query_params.CommandHistoryQueryParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommandHistoryQueryResponse,
        )

    def retrieve_output(
        self,
        command_id: str,
        *,
        sandbox_id: str,
        cursor: str | Omit = omit,
        max_bytes_per_stream: int | Omit = omit,
        max_events_per_stream: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommandHistoryRetrieveOutputResponse:
        """
        Beta: these log reads may change in incompatible ways before general
        availability. Return retained stdout and stderr with timing spans, continuing
        from an opaque byte-position cursor. Each stream's data is base64-encoded
        arbitrary bytes; offsets and sizes refer to decoded bytes. Events describe spans
        within those bytes, with optional observation timestamps in Unix microseconds. A
        truncated stream may skip bytes. is_eof describes the current captured output,
        not command completion; more output may arrive later. Output remains readable
        while the sandbox is stopped. Access requires the sandbox creator or
        sandboxes:exec.

        Args:
          cursor: Output continuation cursor; omit to start at the beginning

          max_bytes_per_stream: Maximum bytes returned per stream

          max_events_per_stream: Maximum timing spans per stream

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        if not command_id:
            raise ValueError(f"Expected a non-empty value for `command_id` but received {command_id!r}")
        return self._get(
            path_template(
                "/api/v2/sandboxes/{sandbox_id}/commands/{command_id}/output",
                sandbox_id=sandbox_id,
                command_id=command_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "max_bytes_per_stream": max_bytes_per_stream,
                        "max_events_per_stream": max_events_per_stream,
                    },
                    command_history_retrieve_output_params.CommandHistoryRetrieveOutputParams,
                ),
            ),
            cast_to=CommandHistoryRetrieveOutputResponse,
        )


class AsyncCommandHistoryResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncCommandHistoryResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return AsyncCommandHistoryResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCommandHistoryResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return AsyncCommandHistoryResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        command_id: str,
        *,
        sandbox_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommandHistory:
        """
        Beta: these log reads may change in incompatible ways before general
        availability. Return metadata for one retained Execute API command. History
        remains readable while the sandbox is stopped. Access requires the sandbox
        creator or sandboxes:exec. Capture and retention may be incomplete; UNKNOWN
        status has no known exit result.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        if not command_id:
            raise ValueError(f"Expected a non-empty value for `command_id` but received {command_id!r}")
        return await self._get(
            path_template(
                "/api/v2/sandboxes/{sandbox_id}/commands/{command_id}", sandbox_id=sandbox_id, command_id=command_id
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommandHistory,
        )

    async def query(
        self,
        sandbox_id: str,
        *,
        cursor: str | Omit = omit,
        filters: command_history_query_params.Filters | Omit = omit,
        page_size: int | Omit = omit,
        since: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommandHistoryQueryResponse:
        """GET with body payload — no resources created.

        Returns the commands matching the
        query passed as the request payload: retained Execute API commands, newest
        first. Beta: these log reads may change in incompatible ways before general
        availability. A cursor continues the first page's listing; even a short or empty
        page may return next_cursor. Continue until next_cursor is null. cursor and
        since are mutually exclusive. Every response carries a tail_cursor; a request
        with since set to it returns the commands that started or changed since, with
        tail_overflow when more changed than page_size; reload the first page when
        tail_overflow is true. History remains readable while the sandbox is stopped.
        Access requires the sandbox creator or sandboxes:exec. Capture and retention may
        be incomplete; UNKNOWN status has no known exit result.

        Args:
          page_size: Maximum commands per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        return await self._post(
            path_template("/api/v2/sandboxes/{sandbox_id}/commands/query", sandbox_id=sandbox_id),
            body=await async_maybe_transform(
                {
                    "cursor": cursor,
                    "filters": filters,
                    "page_size": page_size,
                    "since": since,
                },
                command_history_query_params.CommandHistoryQueryParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommandHistoryQueryResponse,
        )

    async def retrieve_output(
        self,
        command_id: str,
        *,
        sandbox_id: str,
        cursor: str | Omit = omit,
        max_bytes_per_stream: int | Omit = omit,
        max_events_per_stream: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommandHistoryRetrieveOutputResponse:
        """
        Beta: these log reads may change in incompatible ways before general
        availability. Return retained stdout and stderr with timing spans, continuing
        from an opaque byte-position cursor. Each stream's data is base64-encoded
        arbitrary bytes; offsets and sizes refer to decoded bytes. Events describe spans
        within those bytes, with optional observation timestamps in Unix microseconds. A
        truncated stream may skip bytes. is_eof describes the current captured output,
        not command completion; more output may arrive later. Output remains readable
        while the sandbox is stopped. Access requires the sandbox creator or
        sandboxes:exec.

        Args:
          cursor: Output continuation cursor; omit to start at the beginning

          max_bytes_per_stream: Maximum bytes returned per stream

          max_events_per_stream: Maximum timing spans per stream

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        if not command_id:
            raise ValueError(f"Expected a non-empty value for `command_id` but received {command_id!r}")
        return await self._get(
            path_template(
                "/api/v2/sandboxes/{sandbox_id}/commands/{command_id}/output",
                sandbox_id=sandbox_id,
                command_id=command_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "cursor": cursor,
                        "max_bytes_per_stream": max_bytes_per_stream,
                        "max_events_per_stream": max_events_per_stream,
                    },
                    command_history_retrieve_output_params.CommandHistoryRetrieveOutputParams,
                ),
            ),
            cast_to=CommandHistoryRetrieveOutputResponse,
        )


class CommandHistoryResourceWithRawResponse:
    def __init__(self, command_history: CommandHistoryResource) -> None:
        self._command_history = command_history

        self.retrieve = to_raw_response_wrapper(
            command_history.retrieve,
        )
        self.query = to_raw_response_wrapper(
            command_history.query,
        )
        self.retrieve_output = to_raw_response_wrapper(
            command_history.retrieve_output,
        )


class AsyncCommandHistoryResourceWithRawResponse:
    def __init__(self, command_history: AsyncCommandHistoryResource) -> None:
        self._command_history = command_history

        self.retrieve = async_to_raw_response_wrapper(
            command_history.retrieve,
        )
        self.query = async_to_raw_response_wrapper(
            command_history.query,
        )
        self.retrieve_output = async_to_raw_response_wrapper(
            command_history.retrieve_output,
        )


class CommandHistoryResourceWithStreamingResponse:
    def __init__(self, command_history: CommandHistoryResource) -> None:
        self._command_history = command_history

        self.retrieve = to_streamed_response_wrapper(
            command_history.retrieve,
        )
        self.query = to_streamed_response_wrapper(
            command_history.query,
        )
        self.retrieve_output = to_streamed_response_wrapper(
            command_history.retrieve_output,
        )


class AsyncCommandHistoryResourceWithStreamingResponse:
    def __init__(self, command_history: AsyncCommandHistoryResource) -> None:
        self._command_history = command_history

        self.retrieve = async_to_streamed_response_wrapper(
            command_history.retrieve,
        )
        self.query = async_to_streamed_response_wrapper(
            command_history.query,
        )
        self.retrieve_output = async_to_streamed_response_wrapper(
            command_history.retrieve_output,
        )
