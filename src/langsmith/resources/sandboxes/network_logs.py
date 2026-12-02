# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable
from datetime import datetime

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
from ..._base_client import make_request_options
from ...types.sandboxes import network_log_query_params
from ...types.sandboxes.network_activity import NetworkActivity
from ...types.sandboxes.network_log_query_response import NetworkLogQueryResponse

__all__ = ["NetworkLogsResource", "AsyncNetworkLogsResource"]


class NetworkLogsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> NetworkLogsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return NetworkLogsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> NetworkLogsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return NetworkLogsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        activity_id: str,
        *,
        sandbox_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NetworkActivity:
        """
        Beta: these log reads may change in incompatible ways before general
        availability. Return retained metadata for one network activity. Readable while
        the sandbox is stopped. Only retained traffic metadata is returned, not request
        or response bodies, headers, URL paths, or query strings. Capture may be
        incomplete; an empty result does not prove that no traffic occurred. Access
        requires the sandbox creator or sandboxes:exec.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        if not activity_id:
            raise ValueError(f"Expected a non-empty value for `activity_id` but received {activity_id!r}")
        return self._get(
            path_template(
                "/api/v2/sandboxes/{sandbox_id}/network-logs/{activity_id}",
                sandbox_id=sandbox_id,
                activity_id=activity_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NetworkActivity,
        )

    def query(
        self,
        sandbox_id: str,
        *,
        auth_verdicts: SequenceNotStr[str] | Omit = omit,
        cursor: str | Omit = omit,
        destination: str | Omit = omit,
        destination_ports: Iterable[int] | Omit = omit,
        directions: SequenceNotStr[str] | Omit = omit,
        from_: Union[str, datetime] | Omit = omit,
        http_statuses: Iterable[int] | Omit = omit,
        methods: SequenceNotStr[str] | Omit = omit,
        outcomes: SequenceNotStr[str] | Omit = omit,
        page_size: int | Omit = omit,
        parent_activity_id: str | Omit = omit,
        policy_verdicts: SequenceNotStr[str] | Omit = omit,
        protocols: SequenceNotStr[str] | Omit = omit,
        search: str | Omit = omit,
        service_ports: Iterable[int] | Omit = omit,
        since: str | Omit = omit,
        sources: SequenceNotStr[str] | Omit = omit,
        to: Union[str, datetime] | Omit = omit,
        visibility: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NetworkLogQueryResponse:
        """GET with body payload — no resources created.

        Returns the network activities
        matching the query passed as the request payload. Beta: these log reads may
        change in incompatible ways before general availability. Search retained network
        metadata using bounded structured filters and a snapshot cursor, newest first by
        start. Even a short or empty page may return next_cursor; continue until
        next_cursor is null. Every response carries a tail_cursor; a request with since
        set to it returns the activities that started or changed since, with
        tail_overflow when more changed than page_size; reload the first page when
        tail_overflow is true. Readable while the sandbox is stopped. Only retained
        traffic metadata is returned, not request or response bodies, headers, URL
        paths, or query strings. Capture may be incomplete; an empty result does not
        prove that no traffic occurred. Access requires the sandbox creator or
        sandboxes:exec.

        Args:
          page_size: Maximum activities per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        return self._post(
            path_template("/api/v2/sandboxes/{sandbox_id}/network-logs/query", sandbox_id=sandbox_id),
            body=maybe_transform(
                {
                    "auth_verdicts": auth_verdicts,
                    "cursor": cursor,
                    "destination": destination,
                    "destination_ports": destination_ports,
                    "directions": directions,
                    "from_": from_,
                    "http_statuses": http_statuses,
                    "methods": methods,
                    "outcomes": outcomes,
                    "page_size": page_size,
                    "parent_activity_id": parent_activity_id,
                    "policy_verdicts": policy_verdicts,
                    "protocols": protocols,
                    "search": search,
                    "service_ports": service_ports,
                    "since": since,
                    "sources": sources,
                    "to": to,
                    "visibility": visibility,
                },
                network_log_query_params.NetworkLogQueryParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NetworkLogQueryResponse,
        )


class AsyncNetworkLogsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncNetworkLogsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return AsyncNetworkLogsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncNetworkLogsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return AsyncNetworkLogsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        activity_id: str,
        *,
        sandbox_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NetworkActivity:
        """
        Beta: these log reads may change in incompatible ways before general
        availability. Return retained metadata for one network activity. Readable while
        the sandbox is stopped. Only retained traffic metadata is returned, not request
        or response bodies, headers, URL paths, or query strings. Capture may be
        incomplete; an empty result does not prove that no traffic occurred. Access
        requires the sandbox creator or sandboxes:exec.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        if not activity_id:
            raise ValueError(f"Expected a non-empty value for `activity_id` but received {activity_id!r}")
        return await self._get(
            path_template(
                "/api/v2/sandboxes/{sandbox_id}/network-logs/{activity_id}",
                sandbox_id=sandbox_id,
                activity_id=activity_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NetworkActivity,
        )

    async def query(
        self,
        sandbox_id: str,
        *,
        auth_verdicts: SequenceNotStr[str] | Omit = omit,
        cursor: str | Omit = omit,
        destination: str | Omit = omit,
        destination_ports: Iterable[int] | Omit = omit,
        directions: SequenceNotStr[str] | Omit = omit,
        from_: Union[str, datetime] | Omit = omit,
        http_statuses: Iterable[int] | Omit = omit,
        methods: SequenceNotStr[str] | Omit = omit,
        outcomes: SequenceNotStr[str] | Omit = omit,
        page_size: int | Omit = omit,
        parent_activity_id: str | Omit = omit,
        policy_verdicts: SequenceNotStr[str] | Omit = omit,
        protocols: SequenceNotStr[str] | Omit = omit,
        search: str | Omit = omit,
        service_ports: Iterable[int] | Omit = omit,
        since: str | Omit = omit,
        sources: SequenceNotStr[str] | Omit = omit,
        to: Union[str, datetime] | Omit = omit,
        visibility: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NetworkLogQueryResponse:
        """GET with body payload — no resources created.

        Returns the network activities
        matching the query passed as the request payload. Beta: these log reads may
        change in incompatible ways before general availability. Search retained network
        metadata using bounded structured filters and a snapshot cursor, newest first by
        start. Even a short or empty page may return next_cursor; continue until
        next_cursor is null. Every response carries a tail_cursor; a request with since
        set to it returns the activities that started or changed since, with
        tail_overflow when more changed than page_size; reload the first page when
        tail_overflow is true. Readable while the sandbox is stopped. Only retained
        traffic metadata is returned, not request or response bodies, headers, URL
        paths, or query strings. Capture may be incomplete; an empty result does not
        prove that no traffic occurred. Access requires the sandbox creator or
        sandboxes:exec.

        Args:
          page_size: Maximum activities per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        return await self._post(
            path_template("/api/v2/sandboxes/{sandbox_id}/network-logs/query", sandbox_id=sandbox_id),
            body=await async_maybe_transform(
                {
                    "auth_verdicts": auth_verdicts,
                    "cursor": cursor,
                    "destination": destination,
                    "destination_ports": destination_ports,
                    "directions": directions,
                    "from_": from_,
                    "http_statuses": http_statuses,
                    "methods": methods,
                    "outcomes": outcomes,
                    "page_size": page_size,
                    "parent_activity_id": parent_activity_id,
                    "policy_verdicts": policy_verdicts,
                    "protocols": protocols,
                    "search": search,
                    "service_ports": service_ports,
                    "since": since,
                    "sources": sources,
                    "to": to,
                    "visibility": visibility,
                },
                network_log_query_params.NetworkLogQueryParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NetworkLogQueryResponse,
        )


class NetworkLogsResourceWithRawResponse:
    def __init__(self, network_logs: NetworkLogsResource) -> None:
        self._network_logs = network_logs

        self.retrieve = to_raw_response_wrapper(
            network_logs.retrieve,
        )
        self.query = to_raw_response_wrapper(
            network_logs.query,
        )


class AsyncNetworkLogsResourceWithRawResponse:
    def __init__(self, network_logs: AsyncNetworkLogsResource) -> None:
        self._network_logs = network_logs

        self.retrieve = async_to_raw_response_wrapper(
            network_logs.retrieve,
        )
        self.query = async_to_raw_response_wrapper(
            network_logs.query,
        )


class NetworkLogsResourceWithStreamingResponse:
    def __init__(self, network_logs: NetworkLogsResource) -> None:
        self._network_logs = network_logs

        self.retrieve = to_streamed_response_wrapper(
            network_logs.retrieve,
        )
        self.query = to_streamed_response_wrapper(
            network_logs.query,
        )


class AsyncNetworkLogsResourceWithStreamingResponse:
    def __init__(self, network_logs: AsyncNetworkLogsResource) -> None:
        self._network_logs = network_logs

        self.retrieve = async_to_streamed_response_wrapper(
            network_logs.retrieve,
        )
        self.query = async_to_streamed_response_wrapper(
            network_logs.query,
        )
