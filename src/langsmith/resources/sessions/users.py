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
from ...pagination import SyncItemsCursorGetPagination, AsyncItemsCursorGetPagination
from ..._base_client import AsyncPaginator, make_request_options
from ...types.sessions import user_list_params, user_create_params, user_update_params
from ...types.sessions.end_user import EndUser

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

    def create(
        self,
        session_id: str,
        *,
        user_id: str,
        traits: object | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EndUser:
        """
        Stores a user of your application and its traits, such as `name` and `email`,
        for one tracing project. `user_id` is the ID your runs send in
        `metadata.user_id`: 1 to 512 characters. `traits` is an optional JSON object of
        at most 50 keys per request and 16384 bytes as stored, with no null values;
        `name` and `email` must be strings. Creating a user that already exists returns
        409 and never changes the stored traits.

        Args:
          user_id: The user's ID, as sent in metadata.user_id on runs.

          traits: Traits to store, such as name and email. Defaults to an empty object.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._post(
            path_template("/api/v1/platform/sessions/{session_id}/users", session_id=session_id),
            body=maybe_transform(
                {
                    "user_id": user_id,
                    "traits": traits,
                },
                user_create_params.UserCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=EndUser,
        )

    def retrieve(
        self,
        user_id: str,
        *,
        session_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EndUser:
        """
        Returns one user of your application and its traits in a tracing project.
        URL-encode `user_id` in the path, but send a `/` in it as is, not as `%2F`. A
        user ID with a `.` or `..` part, `//`, or a leading `/` cannot be used in the
        path: proxies rewrite it to a different path.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        if not user_id:
            raise ValueError(f"Expected a non-empty value for `user_id` but received {user_id!r}")
        return self._get(
            path_template(
                "/api/v1/platform/sessions/{session_id}/users/{user_id}", session_id=session_id, user_id=user_id
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=EndUser,
        )

    def update(
        self,
        user_id: str,
        *,
        session_id: str,
        traits: object,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EndUser:
        """
        Merges `traits` into the stored traits of an existing user of your application
        in a tracing project: keys you send overwrite stored values, keys you do not
        send are kept, and a key sent as `null` is removed. `traits` is a JSON object of
        at most 50 keys per request; `name` and `email` must be strings or null. The
        merged traits may be at most 16384 bytes as stored. Every successful update sets
        `updated_at`. Updating a user that does not exist returns 404 and never creates
        it. Because the response includes the stored traits, the caller needs permission
        to read runs as well as create them. URL-encode `user_id` in the path, but send
        a `/` in it as is, not as `%2F`. A user ID with a `.` or `..` part, `//`, or a
        leading `/` cannot be used in the path: proxies rewrite it to a different path.

        Args:
          traits: Traits to merge into the stored traits. A key with a null value is removed.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        if not user_id:
            raise ValueError(f"Expected a non-empty value for `user_id` but received {user_id!r}")
        return self._patch(
            path_template(
                "/api/v1/platform/sessions/{session_id}/users/{user_id}", session_id=session_id, user_id=user_id
            ),
            body=maybe_transform({"traits": traits}, user_update_params.UserUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=EndUser,
        )

    def list(
        self,
        session_id: str,
        *,
        cursor: str | Omit = omit,
        page_size: int | Omit = omit,
        user_id_prefix: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncItemsCursorGetPagination[EndUser]:
        """
        Returns one page of the users of your application in a tracing project, most
        recently updated first. `page_size` sets the number of users per page. To get
        the next page, pass the response's `next_cursor` as `cursor` with the same other
        parameters; `next_cursor` is null on the last page. `user_id_prefix` returns
        only users whose `user_id` starts with it, matched literally and
        case-sensitively.

        Args:
          cursor: next_cursor from the previous page

          page_size: Users per page

          user_id_prefix: Return only users whose user_id starts with this text

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._get_api_list(
            path_template("/api/v1/platform/sessions/{session_id}/users", session_id=session_id),
            page=SyncItemsCursorGetPagination[EndUser],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "page_size": page_size,
                        "user_id_prefix": user_id_prefix,
                    },
                    user_list_params.UserListParams,
                ),
            ),
            model=EndUser,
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

    async def create(
        self,
        session_id: str,
        *,
        user_id: str,
        traits: object | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EndUser:
        """
        Stores a user of your application and its traits, such as `name` and `email`,
        for one tracing project. `user_id` is the ID your runs send in
        `metadata.user_id`: 1 to 512 characters. `traits` is an optional JSON object of
        at most 50 keys per request and 16384 bytes as stored, with no null values;
        `name` and `email` must be strings. Creating a user that already exists returns
        409 and never changes the stored traits.

        Args:
          user_id: The user's ID, as sent in metadata.user_id on runs.

          traits: Traits to store, such as name and email. Defaults to an empty object.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return await self._post(
            path_template("/api/v1/platform/sessions/{session_id}/users", session_id=session_id),
            body=await async_maybe_transform(
                {
                    "user_id": user_id,
                    "traits": traits,
                },
                user_create_params.UserCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=EndUser,
        )

    async def retrieve(
        self,
        user_id: str,
        *,
        session_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EndUser:
        """
        Returns one user of your application and its traits in a tracing project.
        URL-encode `user_id` in the path, but send a `/` in it as is, not as `%2F`. A
        user ID with a `.` or `..` part, `//`, or a leading `/` cannot be used in the
        path: proxies rewrite it to a different path.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        if not user_id:
            raise ValueError(f"Expected a non-empty value for `user_id` but received {user_id!r}")
        return await self._get(
            path_template(
                "/api/v1/platform/sessions/{session_id}/users/{user_id}", session_id=session_id, user_id=user_id
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=EndUser,
        )

    async def update(
        self,
        user_id: str,
        *,
        session_id: str,
        traits: object,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EndUser:
        """
        Merges `traits` into the stored traits of an existing user of your application
        in a tracing project: keys you send overwrite stored values, keys you do not
        send are kept, and a key sent as `null` is removed. `traits` is a JSON object of
        at most 50 keys per request; `name` and `email` must be strings or null. The
        merged traits may be at most 16384 bytes as stored. Every successful update sets
        `updated_at`. Updating a user that does not exist returns 404 and never creates
        it. Because the response includes the stored traits, the caller needs permission
        to read runs as well as create them. URL-encode `user_id` in the path, but send
        a `/` in it as is, not as `%2F`. A user ID with a `.` or `..` part, `//`, or a
        leading `/` cannot be used in the path: proxies rewrite it to a different path.

        Args:
          traits: Traits to merge into the stored traits. A key with a null value is removed.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        if not user_id:
            raise ValueError(f"Expected a non-empty value for `user_id` but received {user_id!r}")
        return await self._patch(
            path_template(
                "/api/v1/platform/sessions/{session_id}/users/{user_id}", session_id=session_id, user_id=user_id
            ),
            body=await async_maybe_transform({"traits": traits}, user_update_params.UserUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=EndUser,
        )

    def list(
        self,
        session_id: str,
        *,
        cursor: str | Omit = omit,
        page_size: int | Omit = omit,
        user_id_prefix: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[EndUser, AsyncItemsCursorGetPagination[EndUser]]:
        """
        Returns one page of the users of your application in a tracing project, most
        recently updated first. `page_size` sets the number of users per page. To get
        the next page, pass the response's `next_cursor` as `cursor` with the same other
        parameters; `next_cursor` is null on the last page. `user_id_prefix` returns
        only users whose `user_id` starts with it, matched literally and
        case-sensitively.

        Args:
          cursor: next_cursor from the previous page

          page_size: Users per page

          user_id_prefix: Return only users whose user_id starts with this text

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._get_api_list(
            path_template("/api/v1/platform/sessions/{session_id}/users", session_id=session_id),
            page=AsyncItemsCursorGetPagination[EndUser],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "page_size": page_size,
                        "user_id_prefix": user_id_prefix,
                    },
                    user_list_params.UserListParams,
                ),
            ),
            model=EndUser,
        )


class UsersResourceWithRawResponse:
    def __init__(self, users: UsersResource) -> None:
        self._users = users

        self.create = to_raw_response_wrapper(
            users.create,
        )
        self.retrieve = to_raw_response_wrapper(
            users.retrieve,
        )
        self.update = to_raw_response_wrapper(
            users.update,
        )
        self.list = to_raw_response_wrapper(
            users.list,
        )


class AsyncUsersResourceWithRawResponse:
    def __init__(self, users: AsyncUsersResource) -> None:
        self._users = users

        self.create = async_to_raw_response_wrapper(
            users.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            users.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            users.update,
        )
        self.list = async_to_raw_response_wrapper(
            users.list,
        )


class UsersResourceWithStreamingResponse:
    def __init__(self, users: UsersResource) -> None:
        self._users = users

        self.create = to_streamed_response_wrapper(
            users.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            users.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            users.update,
        )
        self.list = to_streamed_response_wrapper(
            users.list,
        )


class AsyncUsersResourceWithStreamingResponse:
    def __init__(self, users: AsyncUsersResource) -> None:
        self._users = users

        self.create = async_to_streamed_response_wrapper(
            users.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            users.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            users.update,
        )
        self.list = async_to_streamed_response_wrapper(
            users.list,
        )
