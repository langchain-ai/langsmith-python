# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List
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
from ...types.fleet import thread_list_params, thread_create_params, thread_update_params, thread_retrieve_params
from ..._base_client import AsyncPaginator, make_request_options
from ...types.fleet.thread_list_response import ThreadListResponse
from ...types.fleet.thread_create_response import ThreadCreateResponse
from ...types.fleet.thread_update_response import ThreadUpdateResponse
from ...types.fleet.thread_retrieve_response import ThreadRetrieveResponse
from ...types.fleet.thread_activate_sandbox_response import ThreadActivateSandboxResponse

__all__ = ["ThreadsResource", "AsyncThreadsResource"]


class ThreadsResource(SyncAPIResource):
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

    def create(
        self,
        *,
        agent_id: str | Omit = omit,
        if_exists: Literal["do_nothing", "raise"] | Omit = omit,
        metadata: Dict[str, object] | Omit = omit,
        options: thread_create_params.Options | Omit = omit,
        thread_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ThreadCreateResponse:
        """Create a thread, optionally bound to an agent.

        Subsequent runs are started on it
        via `POST /v1/fleet/threads/{thread_id}/runs/stream`.

        Args:
          if_exists: How to handle a thread_id that already exists: "raise" returns an error,
              "do_nothing" returns the existing thread.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/fleet/threads",
            body=maybe_transform(
                {
                    "agent_id": agent_id,
                    "if_exists": if_exists,
                    "metadata": metadata,
                    "options": options,
                    "thread_id": thread_id,
                },
                thread_create_params.ThreadCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ThreadCreateResponse,
        )

    def retrieve(
        self,
        thread_id: str,
        *,
        include: List[Literal["agent"]] | Omit = omit,
        select: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ThreadRetrieveResponse:
        """Returns thread metadata, status, and runtime state for the given thread id.

        A
        thread whose state grew past the size other endpoints will relay is still
        returned in full, with `state_too_large` set — writes to it will fail, so treat
        it as read-only. Past 32 MiB the state cannot be relayed at all and the request
        returns 422. When present, `sandbox.status` reflects the sandbox's current
        status.

        Args:
          include: Relations to include. `agent` adds the current agent id and name.

          select: State keys to keep in `values`, each as `values.<key>`, such as `values.files`.
              Other fields are always returned, and keys the state lacks are left out. Omit to
              return the whole state.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not thread_id:
            raise ValueError(f"Expected a non-empty value for `thread_id` but received {thread_id!r}")
        return self._get(
            path_template("/v1/fleet/threads/{thread_id}", thread_id=thread_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "include": include,
                        "select": select,
                    },
                    thread_retrieve_params.ThreadRetrieveParams,
                ),
            ),
            cast_to=ThreadRetrieveResponse,
        )

    def update(
        self,
        thread_id: str,
        *,
        metadata: thread_update_params.Metadata | Omit = omit,
        title: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ThreadUpdateResponse:
        """Updates thread fields such as title and metadata.

        Omitted fields are unchanged;
        null values clear fields where supported.

        Args:
          title: New thread title. Send null to clear it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not thread_id:
            raise ValueError(f"Expected a non-empty value for `thread_id` but received {thread_id!r}")
        return self._patch(
            path_template("/v1/fleet/threads/{thread_id}", thread_id=thread_id),
            body=maybe_transform(
                {
                    "metadata": metadata,
                    "title": title,
                },
                thread_update_params.ThreadUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ThreadUpdateResponse,
        )

    def list(
        self,
        *,
        agent_id: str | Omit = omit,
        cursor: str | Omit = omit,
        include: List[Literal["agent", "last_message"]] | Omit = omit,
        is_pinned: bool | Omit = omit,
        page_size: int | Omit = omit,
        status: Literal["idle", "busy", "interrupted", "error"] | Omit = omit,
        test_run: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncItemsCursorGetPagination[ThreadListResponse]:
        """
        Returns one page of the caller's recent non-test threads, ordered by latest
        conversation activity. Omit `agent_id` to list across all of the caller's agents
        (an inbox); pass it to scope to a single agent. Results are always limited to
        threads owned by the caller. Returns a slim summary per thread without full
        LangGraph thread state.

        Sort order is fixed to recency descending — `state_updated_at` desc nulls last,
        then `updated_at` desc nulls last, then `created_at` desc. By default only
        non-test threads are returned (`test_run=false`); pass `test_run=true` to list
        test-run threads instead. Pagination is cursor-based; pass `next_cursor` from
        the previous response to fetch the next page.

        Each thread's `title` is sourced from `metadata.thread_title` (fallback
        `metadata.first_message_preview`) and `last_message` from
        `metadata.last_message_preview`, both written by the agent runtime at the end of
        each turn and lazily backfilled on thread open. Neither requires reading
        `values`, keeping the list query cheap.

        Note: `is_pinned` is supported as a temporary filter while pinning lives in
        metadata; it will be removed once pinning becomes a first-class field.

        Args:
          agent_id: Agent UUID. Omit to list the caller's threads across all their agents.

          cursor: Opaque pagination cursor returned by the previous list call.

          include: Comma-separated relations to include. `agent` adds the current agent id and
              name. `last_message` is deprecated and accepted for backward compatibility;
              last_message is always returned when available.

          is_pinned: Filter by pinned state. Temporary; will be removed once pinning is first-class.

          page_size: Items per page (1-100). Default 20.

          status: Filter to a single thread status.

          test_run: Return test-run threads instead of non-test threads. Default false.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/fleet/threads",
            page=SyncItemsCursorGetPagination[ThreadListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "agent_id": agent_id,
                        "cursor": cursor,
                        "include": include,
                        "is_pinned": is_pinned,
                        "page_size": page_size,
                        "status": status,
                        "test_run": test_run,
                    },
                    thread_list_params.ThreadListParams,
                ),
            ),
            model=ThreadListResponse,
        )

    def activate_sandbox(
        self,
        thread_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ThreadActivateSandboxResponse:
        """
        Starts or resumes the sandbox referenced by the thread and returns when it is
        ready. The operation is idempotent. The thread must include
        sandbox.sandbox_slug.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not thread_id:
            raise ValueError(f"Expected a non-empty value for `thread_id` but received {thread_id!r}")
        return self._post(
            path_template("/v1/fleet/threads/{thread_id}/sandbox-activation", thread_id=thread_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ThreadActivateSandboxResponse,
        )


class AsyncThreadsResource(AsyncAPIResource):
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

    async def create(
        self,
        *,
        agent_id: str | Omit = omit,
        if_exists: Literal["do_nothing", "raise"] | Omit = omit,
        metadata: Dict[str, object] | Omit = omit,
        options: thread_create_params.Options | Omit = omit,
        thread_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ThreadCreateResponse:
        """Create a thread, optionally bound to an agent.

        Subsequent runs are started on it
        via `POST /v1/fleet/threads/{thread_id}/runs/stream`.

        Args:
          if_exists: How to handle a thread_id that already exists: "raise" returns an error,
              "do_nothing" returns the existing thread.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/fleet/threads",
            body=await async_maybe_transform(
                {
                    "agent_id": agent_id,
                    "if_exists": if_exists,
                    "metadata": metadata,
                    "options": options,
                    "thread_id": thread_id,
                },
                thread_create_params.ThreadCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ThreadCreateResponse,
        )

    async def retrieve(
        self,
        thread_id: str,
        *,
        include: List[Literal["agent"]] | Omit = omit,
        select: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ThreadRetrieveResponse:
        """Returns thread metadata, status, and runtime state for the given thread id.

        A
        thread whose state grew past the size other endpoints will relay is still
        returned in full, with `state_too_large` set — writes to it will fail, so treat
        it as read-only. Past 32 MiB the state cannot be relayed at all and the request
        returns 422. When present, `sandbox.status` reflects the sandbox's current
        status.

        Args:
          include: Relations to include. `agent` adds the current agent id and name.

          select: State keys to keep in `values`, each as `values.<key>`, such as `values.files`.
              Other fields are always returned, and keys the state lacks are left out. Omit to
              return the whole state.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not thread_id:
            raise ValueError(f"Expected a non-empty value for `thread_id` but received {thread_id!r}")
        return await self._get(
            path_template("/v1/fleet/threads/{thread_id}", thread_id=thread_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "include": include,
                        "select": select,
                    },
                    thread_retrieve_params.ThreadRetrieveParams,
                ),
            ),
            cast_to=ThreadRetrieveResponse,
        )

    async def update(
        self,
        thread_id: str,
        *,
        metadata: thread_update_params.Metadata | Omit = omit,
        title: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ThreadUpdateResponse:
        """Updates thread fields such as title and metadata.

        Omitted fields are unchanged;
        null values clear fields where supported.

        Args:
          title: New thread title. Send null to clear it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not thread_id:
            raise ValueError(f"Expected a non-empty value for `thread_id` but received {thread_id!r}")
        return await self._patch(
            path_template("/v1/fleet/threads/{thread_id}", thread_id=thread_id),
            body=await async_maybe_transform(
                {
                    "metadata": metadata,
                    "title": title,
                },
                thread_update_params.ThreadUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ThreadUpdateResponse,
        )

    def list(
        self,
        *,
        agent_id: str | Omit = omit,
        cursor: str | Omit = omit,
        include: List[Literal["agent", "last_message"]] | Omit = omit,
        is_pinned: bool | Omit = omit,
        page_size: int | Omit = omit,
        status: Literal["idle", "busy", "interrupted", "error"] | Omit = omit,
        test_run: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[ThreadListResponse, AsyncItemsCursorGetPagination[ThreadListResponse]]:
        """
        Returns one page of the caller's recent non-test threads, ordered by latest
        conversation activity. Omit `agent_id` to list across all of the caller's agents
        (an inbox); pass it to scope to a single agent. Results are always limited to
        threads owned by the caller. Returns a slim summary per thread without full
        LangGraph thread state.

        Sort order is fixed to recency descending — `state_updated_at` desc nulls last,
        then `updated_at` desc nulls last, then `created_at` desc. By default only
        non-test threads are returned (`test_run=false`); pass `test_run=true` to list
        test-run threads instead. Pagination is cursor-based; pass `next_cursor` from
        the previous response to fetch the next page.

        Each thread's `title` is sourced from `metadata.thread_title` (fallback
        `metadata.first_message_preview`) and `last_message` from
        `metadata.last_message_preview`, both written by the agent runtime at the end of
        each turn and lazily backfilled on thread open. Neither requires reading
        `values`, keeping the list query cheap.

        Note: `is_pinned` is supported as a temporary filter while pinning lives in
        metadata; it will be removed once pinning becomes a first-class field.

        Args:
          agent_id: Agent UUID. Omit to list the caller's threads across all their agents.

          cursor: Opaque pagination cursor returned by the previous list call.

          include: Comma-separated relations to include. `agent` adds the current agent id and
              name. `last_message` is deprecated and accepted for backward compatibility;
              last_message is always returned when available.

          is_pinned: Filter by pinned state. Temporary; will be removed once pinning is first-class.

          page_size: Items per page (1-100). Default 20.

          status: Filter to a single thread status.

          test_run: Return test-run threads instead of non-test threads. Default false.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/fleet/threads",
            page=AsyncItemsCursorGetPagination[ThreadListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "agent_id": agent_id,
                        "cursor": cursor,
                        "include": include,
                        "is_pinned": is_pinned,
                        "page_size": page_size,
                        "status": status,
                        "test_run": test_run,
                    },
                    thread_list_params.ThreadListParams,
                ),
            ),
            model=ThreadListResponse,
        )

    async def activate_sandbox(
        self,
        thread_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ThreadActivateSandboxResponse:
        """
        Starts or resumes the sandbox referenced by the thread and returns when it is
        ready. The operation is idempotent. The thread must include
        sandbox.sandbox_slug.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not thread_id:
            raise ValueError(f"Expected a non-empty value for `thread_id` but received {thread_id!r}")
        return await self._post(
            path_template("/v1/fleet/threads/{thread_id}/sandbox-activation", thread_id=thread_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ThreadActivateSandboxResponse,
        )


class ThreadsResourceWithRawResponse:
    def __init__(self, threads: ThreadsResource) -> None:
        self._threads = threads

        self.create = to_raw_response_wrapper(
            threads.create,
        )
        self.retrieve = to_raw_response_wrapper(
            threads.retrieve,
        )
        self.update = to_raw_response_wrapper(
            threads.update,
        )
        self.list = to_raw_response_wrapper(
            threads.list,
        )
        self.activate_sandbox = to_raw_response_wrapper(
            threads.activate_sandbox,
        )


class AsyncThreadsResourceWithRawResponse:
    def __init__(self, threads: AsyncThreadsResource) -> None:
        self._threads = threads

        self.create = async_to_raw_response_wrapper(
            threads.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            threads.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            threads.update,
        )
        self.list = async_to_raw_response_wrapper(
            threads.list,
        )
        self.activate_sandbox = async_to_raw_response_wrapper(
            threads.activate_sandbox,
        )


class ThreadsResourceWithStreamingResponse:
    def __init__(self, threads: ThreadsResource) -> None:
        self._threads = threads

        self.create = to_streamed_response_wrapper(
            threads.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            threads.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            threads.update,
        )
        self.list = to_streamed_response_wrapper(
            threads.list,
        )
        self.activate_sandbox = to_streamed_response_wrapper(
            threads.activate_sandbox,
        )


class AsyncThreadsResourceWithStreamingResponse:
    def __init__(self, threads: AsyncThreadsResource) -> None:
        self._threads = threads

        self.create = async_to_streamed_response_wrapper(
            threads.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            threads.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            threads.update,
        )
        self.list = async_to_streamed_response_wrapper(
            threads.list,
        )
        self.activate_sandbox = async_to_streamed_response_wrapper(
            threads.activate_sandbox,
        )
