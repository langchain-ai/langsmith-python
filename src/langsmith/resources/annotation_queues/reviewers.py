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
from ...types.annotation_queues import reviewer_list_params, reviewer_create_params
from ...types.annotation_queues.reviewer_list_response import ReviewerListResponse
from ...types.annotation_queues.reviewer_create_response import ReviewerCreateResponse

__all__ = ["ReviewersResource", "AsyncReviewersResource"]


class ReviewersResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ReviewersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return ReviewersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ReviewersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return ReviewersResourceWithStreamingResponse(self)

    def create(
        self,
        queue_id: str,
        *,
        identity_id: str,
        should_redistribute: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ReviewerCreateResponse:
        """
        Adds a workspace member, by identity ID, to the queue's assigned reviewers.
        Adding someone who is already a reviewer changes nothing and still returns 201.
        Requires permission to update the queue. When multi-reviewer queues are on for
        the workspace and the queue is a single queue, the person must be an active
        workspace member who can update the queue and create feedback, or the request
        fails with 400; if the queue's reviews per item is set, the new reviewer can be
        given pending reviews nobody has opened (see should_redistribute).

        Args:
          identity_id: Identity ID of the workspace member to add: the id in a queue's
              assigned_reviewers, not a user ID.

          should_redistribute: Give the new reviewer pending reviews nobody has opened. Defaults to true. Only
              applies when the queue's reviews per item is a number.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not queue_id:
            raise ValueError(f"Expected a non-empty value for `queue_id` but received {queue_id!r}")
        return self._post(
            path_template("/api/v1/platform/annotation-queues/{queue_id}/reviewers", queue_id=queue_id),
            body=maybe_transform(
                {
                    "identity_id": identity_id,
                    "should_redistribute": should_redistribute,
                },
                reviewer_create_params.ReviewerCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ReviewerCreateResponse,
        )

    def list(
        self,
        queue_id: str,
        *,
        cursor: str | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncItemsCursorGetPagination[ReviewerListResponse]:
        """
        List a queue's reviewers with how many reviews each has waiting, how many they
        have completed, and when they last completed one. Includes everyone on the
        queue's roster and anyone else who has reviewed on the queue, such as people
        removed from the roster; is_on_roster tells them apart. name and email are left
        out when a reviewer cannot be looked up. Only single queues are supported, and
        the endpoint returns 501 unless multi-reviewer is on for the workspace.

        Args:
          cursor: Opaque pagination cursor

          page_size: Page size (max 100)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not queue_id:
            raise ValueError(f"Expected a non-empty value for `queue_id` but received {queue_id!r}")
        return self._get_api_list(
            path_template("/api/v1/platform/annotation-queues/{queue_id}/reviewers", queue_id=queue_id),
            page=SyncItemsCursorGetPagination[ReviewerListResponse],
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
                    reviewer_list_params.ReviewerListParams,
                ),
            ),
            model=ReviewerListResponse,
        )

    def delete(
        self,
        identity_id: str,
        *,
        queue_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Removes a person, by identity ID, from the queue's assigned reviewers.

        Removing
        someone who is not a reviewer changes nothing and still returns 204. Requires
        permission to update the queue. When multi-reviewer queues are on for the
        workspace and the queue is a single queue, their unfinished reviews go to the
        remaining reviewers, and the request fails with 400 if it would leave fewer
        reviewers than the queue's reviews per item.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not queue_id:
            raise ValueError(f"Expected a non-empty value for `queue_id` but received {queue_id!r}")
        if not identity_id:
            raise ValueError(f"Expected a non-empty value for `identity_id` but received {identity_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template(
                "/api/v1/platform/annotation-queues/{queue_id}/reviewers/{identity_id}",
                queue_id=queue_id,
                identity_id=identity_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncReviewersResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncReviewersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return AsyncReviewersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncReviewersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return AsyncReviewersResourceWithStreamingResponse(self)

    async def create(
        self,
        queue_id: str,
        *,
        identity_id: str,
        should_redistribute: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ReviewerCreateResponse:
        """
        Adds a workspace member, by identity ID, to the queue's assigned reviewers.
        Adding someone who is already a reviewer changes nothing and still returns 201.
        Requires permission to update the queue. When multi-reviewer queues are on for
        the workspace and the queue is a single queue, the person must be an active
        workspace member who can update the queue and create feedback, or the request
        fails with 400; if the queue's reviews per item is set, the new reviewer can be
        given pending reviews nobody has opened (see should_redistribute).

        Args:
          identity_id: Identity ID of the workspace member to add: the id in a queue's
              assigned_reviewers, not a user ID.

          should_redistribute: Give the new reviewer pending reviews nobody has opened. Defaults to true. Only
              applies when the queue's reviews per item is a number.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not queue_id:
            raise ValueError(f"Expected a non-empty value for `queue_id` but received {queue_id!r}")
        return await self._post(
            path_template("/api/v1/platform/annotation-queues/{queue_id}/reviewers", queue_id=queue_id),
            body=await async_maybe_transform(
                {
                    "identity_id": identity_id,
                    "should_redistribute": should_redistribute,
                },
                reviewer_create_params.ReviewerCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ReviewerCreateResponse,
        )

    def list(
        self,
        queue_id: str,
        *,
        cursor: str | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[ReviewerListResponse, AsyncItemsCursorGetPagination[ReviewerListResponse]]:
        """
        List a queue's reviewers with how many reviews each has waiting, how many they
        have completed, and when they last completed one. Includes everyone on the
        queue's roster and anyone else who has reviewed on the queue, such as people
        removed from the roster; is_on_roster tells them apart. name and email are left
        out when a reviewer cannot be looked up. Only single queues are supported, and
        the endpoint returns 501 unless multi-reviewer is on for the workspace.

        Args:
          cursor: Opaque pagination cursor

          page_size: Page size (max 100)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not queue_id:
            raise ValueError(f"Expected a non-empty value for `queue_id` but received {queue_id!r}")
        return self._get_api_list(
            path_template("/api/v1/platform/annotation-queues/{queue_id}/reviewers", queue_id=queue_id),
            page=AsyncItemsCursorGetPagination[ReviewerListResponse],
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
                    reviewer_list_params.ReviewerListParams,
                ),
            ),
            model=ReviewerListResponse,
        )

    async def delete(
        self,
        identity_id: str,
        *,
        queue_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Removes a person, by identity ID, from the queue's assigned reviewers.

        Removing
        someone who is not a reviewer changes nothing and still returns 204. Requires
        permission to update the queue. When multi-reviewer queues are on for the
        workspace and the queue is a single queue, their unfinished reviews go to the
        remaining reviewers, and the request fails with 400 if it would leave fewer
        reviewers than the queue's reviews per item.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not queue_id:
            raise ValueError(f"Expected a non-empty value for `queue_id` but received {queue_id!r}")
        if not identity_id:
            raise ValueError(f"Expected a non-empty value for `identity_id` but received {identity_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template(
                "/api/v1/platform/annotation-queues/{queue_id}/reviewers/{identity_id}",
                queue_id=queue_id,
                identity_id=identity_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class ReviewersResourceWithRawResponse:
    def __init__(self, reviewers: ReviewersResource) -> None:
        self._reviewers = reviewers

        self.create = to_raw_response_wrapper(
            reviewers.create,
        )
        self.list = to_raw_response_wrapper(
            reviewers.list,
        )
        self.delete = to_raw_response_wrapper(
            reviewers.delete,
        )


class AsyncReviewersResourceWithRawResponse:
    def __init__(self, reviewers: AsyncReviewersResource) -> None:
        self._reviewers = reviewers

        self.create = async_to_raw_response_wrapper(
            reviewers.create,
        )
        self.list = async_to_raw_response_wrapper(
            reviewers.list,
        )
        self.delete = async_to_raw_response_wrapper(
            reviewers.delete,
        )


class ReviewersResourceWithStreamingResponse:
    def __init__(self, reviewers: ReviewersResource) -> None:
        self._reviewers = reviewers

        self.create = to_streamed_response_wrapper(
            reviewers.create,
        )
        self.list = to_streamed_response_wrapper(
            reviewers.list,
        )
        self.delete = to_streamed_response_wrapper(
            reviewers.delete,
        )


class AsyncReviewersResourceWithStreamingResponse:
    def __init__(self, reviewers: AsyncReviewersResource) -> None:
        self._reviewers = reviewers

        self.create = async_to_streamed_response_wrapper(
            reviewers.create,
        )
        self.list = async_to_streamed_response_wrapper(
            reviewers.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            reviewers.delete,
        )
