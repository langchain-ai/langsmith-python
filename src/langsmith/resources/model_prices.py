# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from datetime import datetime

from ..types import model_price_list_params, model_price_create_params, model_price_update_params
from .._httpx import httpx
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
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
from ..types.model_price import ModelPrice

__all__ = ["ModelPricesResource", "AsyncModelPricesResource"]


class ModelPricesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ModelPricesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return ModelPricesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ModelPricesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return ModelPricesResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        completion_cost: Union[float, str],
        name: str,
        prompt_cost: Union[float, str],
        completion_cost_details: Optional[Dict[str, Union[float, str]]] | Omit = omit,
        match_path: SequenceNotStr[str] | Omit = omit,
        match_pattern: str | Omit = omit,
        model_config_id: Optional[str] | Omit = omit,
        prompt_cost_details: Optional[Dict[str, Union[float, str]]] | Omit = omit,
        prompt_tokens_above: Optional[int] | Omit = omit,
        provider: Optional[str] | Omit = omit,
        start_time: Union[str, datetime, None] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelPrice:
        """
        Price a model for every workspace in the organization.

        To price one of the organization's saved model configurations instead, set
        `model_config_id` and leave out `match_pattern`. The caller also needs
        `organization:manage-model-configs`.

        Args:
          completion_cost: Cost in US dollars per output (completion) token.

          name: Display name for the entry, usually the model name.

          prompt_cost: Cost in US dollars per input (prompt) token.

          completion_cost_details: Cost in US dollars per output token for specific token types, keyed by the token
              detail name the run reports, for example `audio`. Output tokens not covered here
              are priced at `completion_cost`.

          match_path: Invocation parameter keys checked, in order, for the model name when the run
              does not report `ls_model_name` metadata.

          match_pattern: Regular expression matched against the run's model name, for example
              `^gpt-4o-mini$`.

          model_config_id: Saved model configuration this price belongs to. It prices only runs made
              through that configuration, such as LLM gateway requests, and takes precedence
              over prices matched by model name. Set exactly one of this and `match_pattern`;
              a request with both or neither is rejected with 422.

          prompt_cost_details: Cost in US dollars per input token for specific token types, keyed by the token
              detail name the run reports, for example `cache_read`. Input tokens not covered
              here are priced at `prompt_cost`.

          prompt_tokens_above: Only price requests with more input tokens than this, for long-context pricing
              tiers. Null applies to every request.

          provider: Only price runs from this provider (the `ls_provider` metadata,
              case-insensitive), for example `openai` or `anthropic`. Null matches any
              provider.

          start_time: Only price runs that started at or after this time. Null applies to runs from
              any time.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/v1/orgs/current/model-price-map",
            body=maybe_transform(
                {
                    "completion_cost": completion_cost,
                    "name": name,
                    "prompt_cost": prompt_cost,
                    "completion_cost_details": completion_cost_details,
                    "match_path": match_path,
                    "match_pattern": match_pattern,
                    "model_config_id": model_config_id,
                    "prompt_cost_details": prompt_cost_details,
                    "prompt_tokens_above": prompt_tokens_above,
                    "provider": provider,
                    "start_time": start_time,
                },
                model_price_create_params.ModelPriceCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelPrice,
        )

    def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelPrice:
        """
        Get one model price this organization has set.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/api/v1/orgs/current/model-price-map/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelPrice,
        )

    def update(
        self,
        id: str,
        *,
        completion_cost: Union[float, str],
        name: str,
        prompt_cost: Union[float, str],
        completion_cost_details: Optional[Dict[str, Union[float, str]]] | Omit = omit,
        match_path: SequenceNotStr[str] | Omit = omit,
        match_pattern: str | Omit = omit,
        model_config_id: Optional[str] | Omit = omit,
        prompt_cost_details: Optional[Dict[str, Union[float, str]]] | Omit = omit,
        prompt_tokens_above: Optional[int] | Omit = omit,
        provider: Optional[str] | Omit = omit,
        start_time: Union[str, datetime, None] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelPrice:
        """
        Replace every field of a model price this organization has set.

        The request body is the full entry, not a partial update: omitted optional
        fields are reset to their defaults. Costs already recorded on existing runs are
        not recomputed. A model config's price keeps its `model_config_id`, and updating
        it also needs `organization:manage-model-configs`.

        Args:
          completion_cost: Cost in US dollars per output (completion) token.

          name: Display name for the entry, usually the model name.

          prompt_cost: Cost in US dollars per input (prompt) token.

          completion_cost_details: Cost in US dollars per output token for specific token types, keyed by the token
              detail name the run reports, for example `audio`. Output tokens not covered here
              are priced at `completion_cost`.

          match_path: Invocation parameter keys checked, in order, for the model name when the run
              does not report `ls_model_name` metadata.

          match_pattern: Regular expression matched against the run's model name, for example
              `^gpt-4o-mini$`.

          model_config_id: Saved model configuration this price belongs to. It prices only runs made
              through that configuration, such as LLM gateway requests, and takes precedence
              over prices matched by model name. Set exactly one of this and `match_pattern`;
              a request with both or neither is rejected with 422.

          prompt_cost_details: Cost in US dollars per input token for specific token types, keyed by the token
              detail name the run reports, for example `cache_read`. Input tokens not covered
              here are priced at `prompt_cost`.

          prompt_tokens_above: Only price requests with more input tokens than this, for long-context pricing
              tiers. Null applies to every request.

          provider: Only price runs from this provider (the `ls_provider` metadata,
              case-insensitive), for example `openai` or `anthropic`. Null matches any
              provider.

          start_time: Only price runs that started at or after this time. Null applies to runs from
              any time.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._put(
            path_template("/api/v1/orgs/current/model-price-map/{id}", id=id),
            body=maybe_transform(
                {
                    "completion_cost": completion_cost,
                    "name": name,
                    "prompt_cost": prompt_cost,
                    "completion_cost_details": completion_cost_details,
                    "match_path": match_path,
                    "match_pattern": match_pattern,
                    "model_config_id": model_config_id,
                    "prompt_cost_details": prompt_cost_details,
                    "prompt_tokens_above": prompt_tokens_above,
                    "provider": provider,
                    "start_time": start_time,
                },
                model_price_update_params.ModelPriceUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelPrice,
        )

    def list(
        self,
        *,
        cursor: Optional[str] | Omit = omit,
        model_config_id: Optional[SequenceNotStr[str]] | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncItemsCursorGetPagination[ModelPrice]:
        """
        List the model prices set for this organization.

        Returns only the organization's own entries, not the workspace or LangSmith
        default entries a workspace also prices against; list those from a workspace
        with `GET /model-price-map`.

        Args:
          cursor: `next_cursor` from the previous page. Treat as opaque.

          model_config_id: Only return the prices of these saved model configurations. Without it, prices
              that belong to a model configuration are left out.

          page_size: Maximum number of entries to return.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/v1/orgs/current/model-price-map",
            page=SyncItemsCursorGetPagination[ModelPrice],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "model_config_id": model_config_id,
                        "page_size": page_size,
                    },
                    model_price_list_params.ModelPriceListParams,
                ),
            ),
            model=ModelPrice,
        )

    def delete(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete an organization model price, whether or not it exists.

        Deleting a model config's price also needs `organization:manage-model-configs`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/api/v1/orgs/current/model-price-map/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncModelPricesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncModelPricesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return AsyncModelPricesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncModelPricesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return AsyncModelPricesResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        completion_cost: Union[float, str],
        name: str,
        prompt_cost: Union[float, str],
        completion_cost_details: Optional[Dict[str, Union[float, str]]] | Omit = omit,
        match_path: SequenceNotStr[str] | Omit = omit,
        match_pattern: str | Omit = omit,
        model_config_id: Optional[str] | Omit = omit,
        prompt_cost_details: Optional[Dict[str, Union[float, str]]] | Omit = omit,
        prompt_tokens_above: Optional[int] | Omit = omit,
        provider: Optional[str] | Omit = omit,
        start_time: Union[str, datetime, None] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelPrice:
        """
        Price a model for every workspace in the organization.

        To price one of the organization's saved model configurations instead, set
        `model_config_id` and leave out `match_pattern`. The caller also needs
        `organization:manage-model-configs`.

        Args:
          completion_cost: Cost in US dollars per output (completion) token.

          name: Display name for the entry, usually the model name.

          prompt_cost: Cost in US dollars per input (prompt) token.

          completion_cost_details: Cost in US dollars per output token for specific token types, keyed by the token
              detail name the run reports, for example `audio`. Output tokens not covered here
              are priced at `completion_cost`.

          match_path: Invocation parameter keys checked, in order, for the model name when the run
              does not report `ls_model_name` metadata.

          match_pattern: Regular expression matched against the run's model name, for example
              `^gpt-4o-mini$`.

          model_config_id: Saved model configuration this price belongs to. It prices only runs made
              through that configuration, such as LLM gateway requests, and takes precedence
              over prices matched by model name. Set exactly one of this and `match_pattern`;
              a request with both or neither is rejected with 422.

          prompt_cost_details: Cost in US dollars per input token for specific token types, keyed by the token
              detail name the run reports, for example `cache_read`. Input tokens not covered
              here are priced at `prompt_cost`.

          prompt_tokens_above: Only price requests with more input tokens than this, for long-context pricing
              tiers. Null applies to every request.

          provider: Only price runs from this provider (the `ls_provider` metadata,
              case-insensitive), for example `openai` or `anthropic`. Null matches any
              provider.

          start_time: Only price runs that started at or after this time. Null applies to runs from
              any time.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/v1/orgs/current/model-price-map",
            body=await async_maybe_transform(
                {
                    "completion_cost": completion_cost,
                    "name": name,
                    "prompt_cost": prompt_cost,
                    "completion_cost_details": completion_cost_details,
                    "match_path": match_path,
                    "match_pattern": match_pattern,
                    "model_config_id": model_config_id,
                    "prompt_cost_details": prompt_cost_details,
                    "prompt_tokens_above": prompt_tokens_above,
                    "provider": provider,
                    "start_time": start_time,
                },
                model_price_create_params.ModelPriceCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelPrice,
        )

    async def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelPrice:
        """
        Get one model price this organization has set.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/api/v1/orgs/current/model-price-map/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelPrice,
        )

    async def update(
        self,
        id: str,
        *,
        completion_cost: Union[float, str],
        name: str,
        prompt_cost: Union[float, str],
        completion_cost_details: Optional[Dict[str, Union[float, str]]] | Omit = omit,
        match_path: SequenceNotStr[str] | Omit = omit,
        match_pattern: str | Omit = omit,
        model_config_id: Optional[str] | Omit = omit,
        prompt_cost_details: Optional[Dict[str, Union[float, str]]] | Omit = omit,
        prompt_tokens_above: Optional[int] | Omit = omit,
        provider: Optional[str] | Omit = omit,
        start_time: Union[str, datetime, None] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelPrice:
        """
        Replace every field of a model price this organization has set.

        The request body is the full entry, not a partial update: omitted optional
        fields are reset to their defaults. Costs already recorded on existing runs are
        not recomputed. A model config's price keeps its `model_config_id`, and updating
        it also needs `organization:manage-model-configs`.

        Args:
          completion_cost: Cost in US dollars per output (completion) token.

          name: Display name for the entry, usually the model name.

          prompt_cost: Cost in US dollars per input (prompt) token.

          completion_cost_details: Cost in US dollars per output token for specific token types, keyed by the token
              detail name the run reports, for example `audio`. Output tokens not covered here
              are priced at `completion_cost`.

          match_path: Invocation parameter keys checked, in order, for the model name when the run
              does not report `ls_model_name` metadata.

          match_pattern: Regular expression matched against the run's model name, for example
              `^gpt-4o-mini$`.

          model_config_id: Saved model configuration this price belongs to. It prices only runs made
              through that configuration, such as LLM gateway requests, and takes precedence
              over prices matched by model name. Set exactly one of this and `match_pattern`;
              a request with both or neither is rejected with 422.

          prompt_cost_details: Cost in US dollars per input token for specific token types, keyed by the token
              detail name the run reports, for example `cache_read`. Input tokens not covered
              here are priced at `prompt_cost`.

          prompt_tokens_above: Only price requests with more input tokens than this, for long-context pricing
              tiers. Null applies to every request.

          provider: Only price runs from this provider (the `ls_provider` metadata,
              case-insensitive), for example `openai` or `anthropic`. Null matches any
              provider.

          start_time: Only price runs that started at or after this time. Null applies to runs from
              any time.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._put(
            path_template("/api/v1/orgs/current/model-price-map/{id}", id=id),
            body=await async_maybe_transform(
                {
                    "completion_cost": completion_cost,
                    "name": name,
                    "prompt_cost": prompt_cost,
                    "completion_cost_details": completion_cost_details,
                    "match_path": match_path,
                    "match_pattern": match_pattern,
                    "model_config_id": model_config_id,
                    "prompt_cost_details": prompt_cost_details,
                    "prompt_tokens_above": prompt_tokens_above,
                    "provider": provider,
                    "start_time": start_time,
                },
                model_price_update_params.ModelPriceUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ModelPrice,
        )

    def list(
        self,
        *,
        cursor: Optional[str] | Omit = omit,
        model_config_id: Optional[SequenceNotStr[str]] | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[ModelPrice, AsyncItemsCursorGetPagination[ModelPrice]]:
        """
        List the model prices set for this organization.

        Returns only the organization's own entries, not the workspace or LangSmith
        default entries a workspace also prices against; list those from a workspace
        with `GET /model-price-map`.

        Args:
          cursor: `next_cursor` from the previous page. Treat as opaque.

          model_config_id: Only return the prices of these saved model configurations. Without it, prices
              that belong to a model configuration are left out.

          page_size: Maximum number of entries to return.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/v1/orgs/current/model-price-map",
            page=AsyncItemsCursorGetPagination[ModelPrice],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "model_config_id": model_config_id,
                        "page_size": page_size,
                    },
                    model_price_list_params.ModelPriceListParams,
                ),
            ),
            model=ModelPrice,
        )

    async def delete(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete an organization model price, whether or not it exists.

        Deleting a model config's price also needs `organization:manage-model-configs`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/api/v1/orgs/current/model-price-map/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class ModelPricesResourceWithRawResponse:
    def __init__(self, model_prices: ModelPricesResource) -> None:
        self._model_prices = model_prices

        self.create = to_raw_response_wrapper(
            model_prices.create,
        )
        self.retrieve = to_raw_response_wrapper(
            model_prices.retrieve,
        )
        self.update = to_raw_response_wrapper(
            model_prices.update,
        )
        self.list = to_raw_response_wrapper(
            model_prices.list,
        )
        self.delete = to_raw_response_wrapper(
            model_prices.delete,
        )


class AsyncModelPricesResourceWithRawResponse:
    def __init__(self, model_prices: AsyncModelPricesResource) -> None:
        self._model_prices = model_prices

        self.create = async_to_raw_response_wrapper(
            model_prices.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            model_prices.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            model_prices.update,
        )
        self.list = async_to_raw_response_wrapper(
            model_prices.list,
        )
        self.delete = async_to_raw_response_wrapper(
            model_prices.delete,
        )


class ModelPricesResourceWithStreamingResponse:
    def __init__(self, model_prices: ModelPricesResource) -> None:
        self._model_prices = model_prices

        self.create = to_streamed_response_wrapper(
            model_prices.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            model_prices.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            model_prices.update,
        )
        self.list = to_streamed_response_wrapper(
            model_prices.list,
        )
        self.delete = to_streamed_response_wrapper(
            model_prices.delete,
        )


class AsyncModelPricesResourceWithStreamingResponse:
    def __init__(self, model_prices: AsyncModelPricesResource) -> None:
        self._model_prices = model_prices

        self.create = async_to_streamed_response_wrapper(
            model_prices.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            model_prices.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            model_prices.update,
        )
        self.list = async_to_streamed_response_wrapper(
            model_prices.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            model_prices.delete,
        )
