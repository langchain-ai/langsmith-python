# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ..types import tracing_view_list_params, tracing_view_create_params, tracing_view_update_params
from .._httpx import httpx
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..pagination import SyncItemsCursorGetPagination, AsyncItemsCursorGetPagination
from .._base_client import AsyncPaginator, make_request_options
from ..types.tracing_view import TracingView

__all__ = ["TracingViewsResource", "AsyncTracingViewsResource"]


class TracingViewsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> TracingViewsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return TracingViewsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> TracingViewsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return TracingViewsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        compiled: str,
        name: str,
        source: str,
        agent_id: str | Omit = omit,
        runtime_version: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TracingView:
        """
        Creates a tracing custom view in the workspace or in the agent selected by
        agent_id. The request contains the editable component and the JavaScript
        compiled for the selected runtime.

        Args:
          compiled: CommonJS JavaScript produced by the custom view compiler.

          name: Display name for the view.

          source: Editable JSX or TSX component source.

          agent_id: Owning agent ID. Omit to create a workspace view.

          runtime_version: Sandbox runtime version. Use 1 for Preact or 2 for React with Macaw. Defaults
              to 1.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/v1/platform/tracing-views",
            body=maybe_transform(
                {
                    "compiled": compiled,
                    "name": name,
                    "source": source,
                    "agent_id": agent_id,
                    "runtime_version": runtime_version,
                },
                tracing_view_create_params.TracingViewCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TracingView,
        )

    def retrieve(
        self,
        view_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TracingView:
        """
        Gets a saved workspace or agent view by ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not view_id:
            raise ValueError(f"Expected a non-empty value for `view_id` but received {view_id!r}")
        return self._get(
            path_template("/api/v1/platform/tracing-views/{view_id}", view_id=view_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TracingView,
        )

    def update(
        self,
        view_id: str,
        *,
        compiled: str | Omit = omit,
        name: str | Omit = omit,
        runtime_version: int | Omit = omit,
        source: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TracingView:
        """Updates a tracing custom view in the workspace or agent that owns it.

        Omitted
        fields keep their current values. When editing the component, send the new
        source and its compiled JavaScript together.

        Args:
          compiled: CommonJS JavaScript produced by the custom view compiler.

          name: Display name for the view.

          runtime_version: Sandbox runtime version. Use 1 for Preact or 2 for React with Macaw. Send
              compiled JavaScript when changing the runtime.

          source: Editable JSX or TSX component source.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not view_id:
            raise ValueError(f"Expected a non-empty value for `view_id` but received {view_id!r}")
        return self._patch(
            path_template("/api/v1/platform/tracing-views/{view_id}", view_id=view_id),
            body=maybe_transform(
                {
                    "compiled": compiled,
                    "name": name,
                    "runtime_version": runtime_version,
                    "source": source,
                },
                tracing_view_update_params.TracingViewUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TracingView,
        )

    def list(
        self,
        *,
        agent_id: str | Omit = omit,
        cursor: str | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncItemsCursorGetPagination[TracingView]:
        """Lists workspace tracing views.

        With agent_id, includes views owned by that agent
        and workspace views the caller can read.

        Args:
          agent_id: Agent ID. Omit to use the workspace.

          cursor: Cursor returned by the previous page. Use the same workspace and agent scope.

          page_size: Maximum number of tracing views per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/v1/platform/tracing-views",
            page=SyncItemsCursorGetPagination[TracingView],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "agent_id": agent_id,
                        "cursor": cursor,
                        "page_size": page_size,
                    },
                    tracing_view_list_params.TracingViewListParams,
                ),
            ),
            model=TracingView,
        )

    def delete(
        self,
        view_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Deletes a tracing custom view from the workspace or agent that owns it.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not view_id:
            raise ValueError(f"Expected a non-empty value for `view_id` but received {view_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/api/v1/platform/tracing-views/{view_id}", view_id=view_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncTracingViewsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncTracingViewsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return AsyncTracingViewsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncTracingViewsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return AsyncTracingViewsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        compiled: str,
        name: str,
        source: str,
        agent_id: str | Omit = omit,
        runtime_version: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TracingView:
        """
        Creates a tracing custom view in the workspace or in the agent selected by
        agent_id. The request contains the editable component and the JavaScript
        compiled for the selected runtime.

        Args:
          compiled: CommonJS JavaScript produced by the custom view compiler.

          name: Display name for the view.

          source: Editable JSX or TSX component source.

          agent_id: Owning agent ID. Omit to create a workspace view.

          runtime_version: Sandbox runtime version. Use 1 for Preact or 2 for React with Macaw. Defaults
              to 1.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/v1/platform/tracing-views",
            body=await async_maybe_transform(
                {
                    "compiled": compiled,
                    "name": name,
                    "source": source,
                    "agent_id": agent_id,
                    "runtime_version": runtime_version,
                },
                tracing_view_create_params.TracingViewCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TracingView,
        )

    async def retrieve(
        self,
        view_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TracingView:
        """
        Gets a saved workspace or agent view by ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not view_id:
            raise ValueError(f"Expected a non-empty value for `view_id` but received {view_id!r}")
        return await self._get(
            path_template("/api/v1/platform/tracing-views/{view_id}", view_id=view_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TracingView,
        )

    async def update(
        self,
        view_id: str,
        *,
        compiled: str | Omit = omit,
        name: str | Omit = omit,
        runtime_version: int | Omit = omit,
        source: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TracingView:
        """Updates a tracing custom view in the workspace or agent that owns it.

        Omitted
        fields keep their current values. When editing the component, send the new
        source and its compiled JavaScript together.

        Args:
          compiled: CommonJS JavaScript produced by the custom view compiler.

          name: Display name for the view.

          runtime_version: Sandbox runtime version. Use 1 for Preact or 2 for React with Macaw. Send
              compiled JavaScript when changing the runtime.

          source: Editable JSX or TSX component source.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not view_id:
            raise ValueError(f"Expected a non-empty value for `view_id` but received {view_id!r}")
        return await self._patch(
            path_template("/api/v1/platform/tracing-views/{view_id}", view_id=view_id),
            body=await async_maybe_transform(
                {
                    "compiled": compiled,
                    "name": name,
                    "runtime_version": runtime_version,
                    "source": source,
                },
                tracing_view_update_params.TracingViewUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TracingView,
        )

    def list(
        self,
        *,
        agent_id: str | Omit = omit,
        cursor: str | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[TracingView, AsyncItemsCursorGetPagination[TracingView]]:
        """Lists workspace tracing views.

        With agent_id, includes views owned by that agent
        and workspace views the caller can read.

        Args:
          agent_id: Agent ID. Omit to use the workspace.

          cursor: Cursor returned by the previous page. Use the same workspace and agent scope.

          page_size: Maximum number of tracing views per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/v1/platform/tracing-views",
            page=AsyncItemsCursorGetPagination[TracingView],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "agent_id": agent_id,
                        "cursor": cursor,
                        "page_size": page_size,
                    },
                    tracing_view_list_params.TracingViewListParams,
                ),
            ),
            model=TracingView,
        )

    async def delete(
        self,
        view_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Deletes a tracing custom view from the workspace or agent that owns it.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not view_id:
            raise ValueError(f"Expected a non-empty value for `view_id` but received {view_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/api/v1/platform/tracing-views/{view_id}", view_id=view_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class TracingViewsResourceWithRawResponse:
    def __init__(self, tracing_views: TracingViewsResource) -> None:
        self._tracing_views = tracing_views

        self.create = to_raw_response_wrapper(
            tracing_views.create,
        )
        self.retrieve = to_raw_response_wrapper(
            tracing_views.retrieve,
        )
        self.update = to_raw_response_wrapper(
            tracing_views.update,
        )
        self.list = to_raw_response_wrapper(
            tracing_views.list,
        )
        self.delete = to_raw_response_wrapper(
            tracing_views.delete,
        )


class AsyncTracingViewsResourceWithRawResponse:
    def __init__(self, tracing_views: AsyncTracingViewsResource) -> None:
        self._tracing_views = tracing_views

        self.create = async_to_raw_response_wrapper(
            tracing_views.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            tracing_views.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            tracing_views.update,
        )
        self.list = async_to_raw_response_wrapper(
            tracing_views.list,
        )
        self.delete = async_to_raw_response_wrapper(
            tracing_views.delete,
        )


class TracingViewsResourceWithStreamingResponse:
    def __init__(self, tracing_views: TracingViewsResource) -> None:
        self._tracing_views = tracing_views

        self.create = to_streamed_response_wrapper(
            tracing_views.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            tracing_views.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            tracing_views.update,
        )
        self.list = to_streamed_response_wrapper(
            tracing_views.list,
        )
        self.delete = to_streamed_response_wrapper(
            tracing_views.delete,
        )


class AsyncTracingViewsResourceWithStreamingResponse:
    def __init__(self, tracing_views: AsyncTracingViewsResource) -> None:
        self._tracing_views = tracing_views

        self.create = async_to_streamed_response_wrapper(
            tracing_views.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            tracing_views.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            tracing_views.update,
        )
        self.list = async_to_streamed_response_wrapper(
            tracing_views.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            tracing_views.delete,
        )
