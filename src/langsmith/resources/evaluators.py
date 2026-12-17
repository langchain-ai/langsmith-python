# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import typing_extensions
from typing import Dict, Union, Iterable, Optional
from datetime import datetime
from typing_extensions import Literal

from ..types import (
    evaluator_list_params,
    evaluator_list_v2_params,
    evaluator_create_rule_params,
    evaluator_create_decision_model_params,
    evaluator_create_trajectory_model_params,
)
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
from ..pagination import SyncItemsCursorGetPagination, AsyncItemsCursorGetPagination
from ..types.rule import Rule
from .._base_client import AsyncPaginator, make_request_options
from ..types.evaluator import Evaluator
from ..types.evaluator_list_response import EvaluatorListResponse
from ..types.evaluator_webhook_param import EvaluatorWebhookParam
from ..types.evaluator_top_level_param import EvaluatorTopLevelParam
from ..types.code_evaluator_top_level_param import CodeEvaluatorTopLevelParam
from ..types.evaluator_pagerduty_alert_param import EvaluatorPagerdutyAlertParam

__all__ = ["EvaluatorsResource", "AsyncEvaluatorsResource"]


class EvaluatorsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> EvaluatorsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return EvaluatorsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> EvaluatorsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return EvaluatorsResourceWithStreamingResponse(self)

    @typing_extensions.deprecated(
        "Use evaluators.list_v2() instead, which calls GET /api/v2/runs/rules and returns cursor-paginated results. Will be removed on Apr 1, 2027."
    )
    def list(
        self,
        *,
        id: Optional[SequenceNotStr[str]] | Omit = omit,
        dataset_id: Optional[str] | Omit = omit,
        evaluator_id: Optional[str] | Omit = omit,
        include_backfill_progress: bool | Omit = omit,
        name_contains: Optional[str] | Omit = omit,
        session_id: Optional[str] | Omit = omit,
        tag_value_id: Optional[SequenceNotStr[str]] | Omit = omit,
        type: Optional[Literal["session", "dataset"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EvaluatorListResponse:
        """List run rules.

        Supplied filters are combined; a rule must match all of them.

        Deprecated: use GET /api/v2/runs/rules, which returns cursor-paginated results.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/v1/runs/rules",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "id": id,
                        "dataset_id": dataset_id,
                        "evaluator_id": evaluator_id,
                        "include_backfill_progress": include_backfill_progress,
                        "name_contains": name_contains,
                        "session_id": session_id,
                        "tag_value_id": tag_value_id,
                        "type": type,
                    },
                    evaluator_list_params.EvaluatorListParams,
                ),
            ),
            cast_to=EvaluatorListResponse,
        )

    def create_decision_model(
        self,
        *,
        display_name: str,
        prompt: Iterable[Iterable[object]],
        questions: Dict[str, evaluator_create_decision_model_params.Questions],
        base_url: Optional[str] | Omit = omit,
        dataset_id: Optional[str] | Omit = omit,
        filter: Optional[str] | Omit = omit,
        group_by: Optional[Literal["thread_id"]] | Omit = omit,
        max_retries: Optional[int] | Omit = omit,
        model: Optional[str] | Omit = omit,
        model_headers: Optional[Dict[str, str]] | Omit = omit,
        playground_settings_id: Optional[str] | Omit = omit,
        provider: Literal["typesafe", "typesafe_compatible", "openai_decisions", "azure_openai_decisions"]
        | Omit = omit,
        sampling_rate: float | Omit = omit,
        session_id: Optional[str] | Omit = omit,
        template_format: Literal["mustache", "f-string"] | Omit = omit,
        timeout_seconds: Optional[int] | Omit = omit,
        variable_mapping: Optional[Dict[str, str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Evaluator:
        """
        Create a decision-model evaluator (Jev, SemIf or OpenAI Decisions) from its
        prompt and questions, and attach it to a project or dataset. Each question's key
        becomes a feedback key.

        Args:
          display_name: The evaluator's name.

          prompt: The prompt the model reads, as (role, template) pairs.

          questions: The questions, keyed by feedback key, in the order to ask them.

          base_url: Call this endpoint directly instead of through the LangSmith gateway, with the
              workspace's TYPESAFE_API_KEY or OPENAI_API_KEY secret. Required for
              typesafe_compatible. For azure_openai_decisions, the Azure OpenAI resource
              endpoint (required), called with the AZURE_OPENAI_API_KEY secret.

          dataset_id: The dataset whose experiments to evaluate.

          filter: Only evaluate runs that match this filter.

          group_by: Set to thread_id to evaluate each thread once it goes idle, instead of each run.
              Requires session_id. Decision models don't support trajectory_id.

          max_retries: How many times to retry a failed model call. openai_decisions and
              azure_openai_decisions only.

          model: Defaults to jev-latest for typesafe and gpt-6-luna for openai_decisions. Use
              semif-qwen3.5-4b for SemIf. For azure_openai_decisions, the deployment name
              (required).

          model_headers: Headers sent with each model call. They are saved in the evaluator's prompt as
              given, so do not put API keys here.

          playground_settings_id: A saved model configuration to start from: its model, endpoint, key and settings
              apply unless set here.

          provider: typesafe for Jev and SemIf, typesafe_compatible for a TypeSafe-compatible
              endpoint, openai_decisions, or azure_openai_decisions for the Decisions API on
              an Azure OpenAI resource.

          sampling_rate: The fraction of runs to evaluate.

          session_id: The tracing project to evaluate.

          timeout_seconds: Seconds to wait for each model call. openai_decisions and azure_openai_decisions
              only.

          variable_mapping: Maps the prompt's variables to run fields.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/v1/runs/rules/decision-models",
            body=maybe_transform(
                {
                    "display_name": display_name,
                    "prompt": prompt,
                    "questions": questions,
                    "base_url": base_url,
                    "dataset_id": dataset_id,
                    "filter": filter,
                    "group_by": group_by,
                    "max_retries": max_retries,
                    "model": model,
                    "model_headers": model_headers,
                    "playground_settings_id": playground_settings_id,
                    "provider": provider,
                    "sampling_rate": sampling_rate,
                    "session_id": session_id,
                    "template_format": template_format,
                    "timeout_seconds": timeout_seconds,
                    "variable_mapping": variable_mapping,
                },
                evaluator_create_decision_model_params.EvaluatorCreateDecisionModelParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Evaluator,
        )

    def create_rule(
        self,
        *,
        display_name: str,
        sampling_rate: float,
        add_to_annotation_queue_id: Optional[str] | Omit = omit,
        add_to_dataset_id: Optional[str] | Omit = omit,
        add_to_dataset_prefer_correction: bool | Omit = omit,
        alerts: Optional[Iterable[EvaluatorPagerdutyAlertParam]] | Omit = omit,
        backfill_from: Union[str, datetime, None] | Omit = omit,
        code_evaluators: Optional[Iterable[CodeEvaluatorTopLevelParam]] | Omit = omit,
        create_alignment_queue: bool | Omit = omit,
        dataset_id: Optional[str] | Omit = omit,
        evaluator_id: Optional[str] | Omit = omit,
        evaluator_version: Optional[int] | Omit = omit,
        evaluators: Optional[Iterable[EvaluatorTopLevelParam]] | Omit = omit,
        extend_annotation_queue_trace_retention: Optional[bool] | Omit = omit,
        extend_dataset_trace_retention: Optional[bool] | Omit = omit,
        extend_evaluator_trace_retention: bool | Omit = omit,
        extend_only: bool | Omit = omit,
        extend_webhook_trace_retention: Optional[bool] | Omit = omit,
        filter: Optional[str] | Omit = omit,
        group_by: Optional[Literal["thread_id", "trajectory_id"]] | Omit = omit,
        include_extended_stats: bool | Omit = omit,
        is_enabled: bool | Omit = omit,
        is_tracing_disabled: bool | Omit = omit,
        num_few_shot_examples: Optional[int] | Omit = omit,
        session_id: Optional[str] | Omit = omit,
        spend_limit: Optional[evaluator_create_rule_params.SpendLimit] | Omit = omit,
        thread_filter: Optional[str] | Omit = omit,
        trace_filter: Optional[str] | Omit = omit,
        tracer_session_issue_id: Optional[str] | Omit = omit,
        transient: bool | Omit = omit,
        tree_filter: Optional[str] | Omit = omit,
        use_corrections_dataset: bool | Omit = omit,
        webhooks: Optional[Iterable[EvaluatorWebhookParam]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Evaluator:
        """
        Create a run rule (automation) on a tracing project or dataset.

        The rule picks runs by filter and sampling rate, then evaluates them, adds them
        to an annotation queue or dataset, or sends them to webhooks. Set exactly one of
        session_id and dataset_id. Requires the rules:create permission.

        Args:
          display_name: Name of the rule.

          sampling_rate: Fraction of matching runs the rule processes, from 0 to 1. 1 processes every
              matching run; 0 processes none.

          add_to_annotation_queue_id: ID of an annotation queue to add matching runs to.

          add_to_dataset_id: ID of a dataset to add matching runs to as examples.

          add_to_dataset_prefer_correction: Whether examples added to add_to_dataset_id use a run's corrected output when it
              has one. Needs add_to_dataset_id.

          alerts: No longer supported. A non-empty list is rejected.

          backfill_from: Start time (RFC 3339) of a one-time backfill over runs that already exist. Unset
              processes only runs that arrive after the rule is created. A backfill starts
              only when the rule is created.

          code_evaluators: An inline code evaluator for the rule, as a list of one item with code and
              language (python or javascript).

          create_alignment_queue: Whether to create an annotation queue for aligning the evaluator with human
              judgments. Needs an LLM evaluator.

          dataset_id: ID of the dataset whose experiment runs the rule processes. Set exactly one of
              session_id and dataset_id.

          evaluator_id: ID of an existing evaluator to attach to the rule, instead of an inline
              evaluator.

          evaluator_version: Version of the evaluator format. Ignored on create, where the server picks the
              version; on update, unset keeps the stored version.

          evaluators: An inline LLM-as-judge evaluator for the rule, as a list of one item with a
              structured key (prompt, model, schema, variable_mapping). A rule has at most one
              evaluator across evaluators, code_evaluators and evaluator_id.

          extend_annotation_queue_trace_retention: Whether traces the rule adds to an annotation queue upgrade to extended
              retention. Unset means true, or false on a transient rule.

          extend_dataset_trace_retention: Whether traces the rule adds to a dataset upgrade to extended retention. Unset
              means false.

          extend_evaluator_trace_retention: Whether traces the evaluator scores upgrade to extended retention. Needs an
              evaluator; not allowed on dataset rules. On a project rule with an evaluator,
              omitting it turns it on.

          extend_only: Whether the rule upgrades matching traces to extended retention. With no
              evaluator or other action set, that is all it does.

          extend_webhook_trace_retention: Whether traces the rule sends to a webhook upgrade to extended retention. Unset
              means false.

          filter: Run filter in the LangSmith filter query language, for example eq(is_root,
              true). Only runs that match are processed. Empty matches every run.

          group_by: Process whole threads (thread_id) or agent trajectories (trajectory_id) instead
              of each run. Unset processes each run. Ignored on dataset rules.

          include_extended_stats: Whether to give the evaluator and webhooks per-type token and cost details for
              each run. Not for thread or trajectory rules.

          is_enabled: Whether the rule processes new runs. A disabled rule does nothing.

          is_tracing_disabled: Whether to skip tracing the evaluator's own runs. Set to false to record each
              evaluation as a trace.

          num_few_shot_examples: How many examples from the corrections dataset to include in the evaluator
              prompt. Used with use_corrections_dataset.

          session_id: ID of the tracing project whose runs the rule processes. Set exactly one of
              session_id and dataset_id.

          spend_limit: Model spend cap for the rule's evaluator, with limit_usd and window (weekly).

          thread_filter: Filter applied to threads. Only for rules with group_by set to thread_id or
              trajectory_id.

          trace_filter: Filter applied to the root run of each run's trace. Only runs whose trace root
              matches are processed.

          tracer_session_issue_id: ID of an issue in the project that this rule's evaluator was created for.
              Records the evaluator on the issue. Needs session_id.

          transient: Whether the rule is a one-off backfill, deleted once it has processed the runs
              up to its creation time.

          tree_filter: Filter applied to the other runs in each run's trace. Only runs whose trace
              contains a matching run are processed.

          use_corrections_dataset: Whether to store human corrections of the evaluator's feedback in a corrections
              dataset and use them as few-shot examples. Needs an LLM evaluator with a single
              feedback key.

          webhooks: Webhooks to POST matching runs to, each with a url and optional headers.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/v1/runs/rules",
            body=maybe_transform(
                {
                    "display_name": display_name,
                    "sampling_rate": sampling_rate,
                    "add_to_annotation_queue_id": add_to_annotation_queue_id,
                    "add_to_dataset_id": add_to_dataset_id,
                    "add_to_dataset_prefer_correction": add_to_dataset_prefer_correction,
                    "alerts": alerts,
                    "backfill_from": backfill_from,
                    "code_evaluators": code_evaluators,
                    "create_alignment_queue": create_alignment_queue,
                    "dataset_id": dataset_id,
                    "evaluator_id": evaluator_id,
                    "evaluator_version": evaluator_version,
                    "evaluators": evaluators,
                    "extend_annotation_queue_trace_retention": extend_annotation_queue_trace_retention,
                    "extend_dataset_trace_retention": extend_dataset_trace_retention,
                    "extend_evaluator_trace_retention": extend_evaluator_trace_retention,
                    "extend_only": extend_only,
                    "extend_webhook_trace_retention": extend_webhook_trace_retention,
                    "filter": filter,
                    "group_by": group_by,
                    "include_extended_stats": include_extended_stats,
                    "is_enabled": is_enabled,
                    "is_tracing_disabled": is_tracing_disabled,
                    "num_few_shot_examples": num_few_shot_examples,
                    "session_id": session_id,
                    "spend_limit": spend_limit,
                    "thread_filter": thread_filter,
                    "trace_filter": trace_filter,
                    "tracer_session_issue_id": tracer_session_issue_id,
                    "transient": transient,
                    "tree_filter": tree_filter,
                    "use_corrections_dataset": use_corrections_dataset,
                    "webhooks": webhooks,
                },
                evaluator_create_rule_params.EvaluatorCreateRuleParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Evaluator,
        )

    def create_trajectory_model(
        self,
        *,
        display_name: str,
        questions: Dict[str, evaluator_create_trajectory_model_params.Questions],
        session_id: str,
        filter: Optional[str] | Omit = omit,
        sampling_rate: float | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Evaluator:
        """
        Create a raven-1 trajectory model evaluator from its questions, and attach it to
        a project to evaluate each thread's trajectory once the thread goes idle. Each
        question's key becomes a feedback key. Requires an organization admin to turn on
        raven-1.

        Args:
          display_name: The evaluator's name.

          questions: The questions, keyed by feedback key, in the order to ask them. Choice questions
              take up to 16 options.

          session_id: The tracing project whose threads to evaluate.

          filter: Only evaluate threads whose runs match this filter.

          sampling_rate: The fraction of threads to evaluate.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/v1/runs/rules/trajectory-models",
            body=maybe_transform(
                {
                    "display_name": display_name,
                    "questions": questions,
                    "session_id": session_id,
                    "filter": filter,
                    "sampling_rate": sampling_rate,
                },
                evaluator_create_trajectory_model_params.EvaluatorCreateTrajectoryModelParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Evaluator,
        )

    def list_v2(
        self,
        *,
        id: SequenceNotStr[str] | Omit = omit,
        cursor: str | Omit = omit,
        dataset_id: str | Omit = omit,
        evaluator_id: str | Omit = omit,
        include_backfill_progress: bool | Omit = omit,
        name_contains: str | Omit = omit,
        page_size: int | Omit = omit,
        project_id: str | Omit = omit,
        tag_value_id: SequenceNotStr[str] | Omit = omit,
        type: Literal["PROJECT", "DATASET"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncItemsCursorGetPagination[Rule]:
        """List workspace rules in descending updated_at and id order.

        Filters combine with
        AND. Pass next_cursor unchanged with the same filters to continue; concurrent
        changes can affect later pages.

        Args:
          id: Rule UUIDs

          cursor: Cursor from the previous page

          dataset_id: Source dataset UUID

          evaluator_id: Linked evaluator UUID

          include_backfill_progress: Include backfill progress

          name_contains: Case-insensitive display-name pattern

          page_size: Page size

          project_id: Source project UUID

          tag_value_id: Source must have every tag UUID

          type: Rule source type

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/v2/runs/rules",
            page=SyncItemsCursorGetPagination[Rule],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "id": id,
                        "cursor": cursor,
                        "dataset_id": dataset_id,
                        "evaluator_id": evaluator_id,
                        "include_backfill_progress": include_backfill_progress,
                        "name_contains": name_contains,
                        "page_size": page_size,
                        "project_id": project_id,
                        "tag_value_id": tag_value_id,
                        "type": type,
                    },
                    evaluator_list_v2_params.EvaluatorListV2Params,
                ),
            ),
            model=Rule,
        )


class AsyncEvaluatorsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncEvaluatorsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return AsyncEvaluatorsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncEvaluatorsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return AsyncEvaluatorsResourceWithStreamingResponse(self)

    @typing_extensions.deprecated(
        "Use evaluators.list_v2() instead, which calls GET /api/v2/runs/rules and returns cursor-paginated results. Will be removed on Apr 1, 2027."
    )
    async def list(
        self,
        *,
        id: Optional[SequenceNotStr[str]] | Omit = omit,
        dataset_id: Optional[str] | Omit = omit,
        evaluator_id: Optional[str] | Omit = omit,
        include_backfill_progress: bool | Omit = omit,
        name_contains: Optional[str] | Omit = omit,
        session_id: Optional[str] | Omit = omit,
        tag_value_id: Optional[SequenceNotStr[str]] | Omit = omit,
        type: Optional[Literal["session", "dataset"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EvaluatorListResponse:
        """List run rules.

        Supplied filters are combined; a rule must match all of them.

        Deprecated: use GET /api/v2/runs/rules, which returns cursor-paginated results.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/v1/runs/rules",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "id": id,
                        "dataset_id": dataset_id,
                        "evaluator_id": evaluator_id,
                        "include_backfill_progress": include_backfill_progress,
                        "name_contains": name_contains,
                        "session_id": session_id,
                        "tag_value_id": tag_value_id,
                        "type": type,
                    },
                    evaluator_list_params.EvaluatorListParams,
                ),
            ),
            cast_to=EvaluatorListResponse,
        )

    async def create_decision_model(
        self,
        *,
        display_name: str,
        prompt: Iterable[Iterable[object]],
        questions: Dict[str, evaluator_create_decision_model_params.Questions],
        base_url: Optional[str] | Omit = omit,
        dataset_id: Optional[str] | Omit = omit,
        filter: Optional[str] | Omit = omit,
        group_by: Optional[Literal["thread_id"]] | Omit = omit,
        max_retries: Optional[int] | Omit = omit,
        model: Optional[str] | Omit = omit,
        model_headers: Optional[Dict[str, str]] | Omit = omit,
        playground_settings_id: Optional[str] | Omit = omit,
        provider: Literal["typesafe", "typesafe_compatible", "openai_decisions", "azure_openai_decisions"]
        | Omit = omit,
        sampling_rate: float | Omit = omit,
        session_id: Optional[str] | Omit = omit,
        template_format: Literal["mustache", "f-string"] | Omit = omit,
        timeout_seconds: Optional[int] | Omit = omit,
        variable_mapping: Optional[Dict[str, str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Evaluator:
        """
        Create a decision-model evaluator (Jev, SemIf or OpenAI Decisions) from its
        prompt and questions, and attach it to a project or dataset. Each question's key
        becomes a feedback key.

        Args:
          display_name: The evaluator's name.

          prompt: The prompt the model reads, as (role, template) pairs.

          questions: The questions, keyed by feedback key, in the order to ask them.

          base_url: Call this endpoint directly instead of through the LangSmith gateway, with the
              workspace's TYPESAFE_API_KEY or OPENAI_API_KEY secret. Required for
              typesafe_compatible. For azure_openai_decisions, the Azure OpenAI resource
              endpoint (required), called with the AZURE_OPENAI_API_KEY secret.

          dataset_id: The dataset whose experiments to evaluate.

          filter: Only evaluate runs that match this filter.

          group_by: Set to thread_id to evaluate each thread once it goes idle, instead of each run.
              Requires session_id. Decision models don't support trajectory_id.

          max_retries: How many times to retry a failed model call. openai_decisions and
              azure_openai_decisions only.

          model: Defaults to jev-latest for typesafe and gpt-6-luna for openai_decisions. Use
              semif-qwen3.5-4b for SemIf. For azure_openai_decisions, the deployment name
              (required).

          model_headers: Headers sent with each model call. They are saved in the evaluator's prompt as
              given, so do not put API keys here.

          playground_settings_id: A saved model configuration to start from: its model, endpoint, key and settings
              apply unless set here.

          provider: typesafe for Jev and SemIf, typesafe_compatible for a TypeSafe-compatible
              endpoint, openai_decisions, or azure_openai_decisions for the Decisions API on
              an Azure OpenAI resource.

          sampling_rate: The fraction of runs to evaluate.

          session_id: The tracing project to evaluate.

          timeout_seconds: Seconds to wait for each model call. openai_decisions and azure_openai_decisions
              only.

          variable_mapping: Maps the prompt's variables to run fields.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/v1/runs/rules/decision-models",
            body=await async_maybe_transform(
                {
                    "display_name": display_name,
                    "prompt": prompt,
                    "questions": questions,
                    "base_url": base_url,
                    "dataset_id": dataset_id,
                    "filter": filter,
                    "group_by": group_by,
                    "max_retries": max_retries,
                    "model": model,
                    "model_headers": model_headers,
                    "playground_settings_id": playground_settings_id,
                    "provider": provider,
                    "sampling_rate": sampling_rate,
                    "session_id": session_id,
                    "template_format": template_format,
                    "timeout_seconds": timeout_seconds,
                    "variable_mapping": variable_mapping,
                },
                evaluator_create_decision_model_params.EvaluatorCreateDecisionModelParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Evaluator,
        )

    async def create_rule(
        self,
        *,
        display_name: str,
        sampling_rate: float,
        add_to_annotation_queue_id: Optional[str] | Omit = omit,
        add_to_dataset_id: Optional[str] | Omit = omit,
        add_to_dataset_prefer_correction: bool | Omit = omit,
        alerts: Optional[Iterable[EvaluatorPagerdutyAlertParam]] | Omit = omit,
        backfill_from: Union[str, datetime, None] | Omit = omit,
        code_evaluators: Optional[Iterable[CodeEvaluatorTopLevelParam]] | Omit = omit,
        create_alignment_queue: bool | Omit = omit,
        dataset_id: Optional[str] | Omit = omit,
        evaluator_id: Optional[str] | Omit = omit,
        evaluator_version: Optional[int] | Omit = omit,
        evaluators: Optional[Iterable[EvaluatorTopLevelParam]] | Omit = omit,
        extend_annotation_queue_trace_retention: Optional[bool] | Omit = omit,
        extend_dataset_trace_retention: Optional[bool] | Omit = omit,
        extend_evaluator_trace_retention: bool | Omit = omit,
        extend_only: bool | Omit = omit,
        extend_webhook_trace_retention: Optional[bool] | Omit = omit,
        filter: Optional[str] | Omit = omit,
        group_by: Optional[Literal["thread_id", "trajectory_id"]] | Omit = omit,
        include_extended_stats: bool | Omit = omit,
        is_enabled: bool | Omit = omit,
        is_tracing_disabled: bool | Omit = omit,
        num_few_shot_examples: Optional[int] | Omit = omit,
        session_id: Optional[str] | Omit = omit,
        spend_limit: Optional[evaluator_create_rule_params.SpendLimit] | Omit = omit,
        thread_filter: Optional[str] | Omit = omit,
        trace_filter: Optional[str] | Omit = omit,
        tracer_session_issue_id: Optional[str] | Omit = omit,
        transient: bool | Omit = omit,
        tree_filter: Optional[str] | Omit = omit,
        use_corrections_dataset: bool | Omit = omit,
        webhooks: Optional[Iterable[EvaluatorWebhookParam]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Evaluator:
        """
        Create a run rule (automation) on a tracing project or dataset.

        The rule picks runs by filter and sampling rate, then evaluates them, adds them
        to an annotation queue or dataset, or sends them to webhooks. Set exactly one of
        session_id and dataset_id. Requires the rules:create permission.

        Args:
          display_name: Name of the rule.

          sampling_rate: Fraction of matching runs the rule processes, from 0 to 1. 1 processes every
              matching run; 0 processes none.

          add_to_annotation_queue_id: ID of an annotation queue to add matching runs to.

          add_to_dataset_id: ID of a dataset to add matching runs to as examples.

          add_to_dataset_prefer_correction: Whether examples added to add_to_dataset_id use a run's corrected output when it
              has one. Needs add_to_dataset_id.

          alerts: No longer supported. A non-empty list is rejected.

          backfill_from: Start time (RFC 3339) of a one-time backfill over runs that already exist. Unset
              processes only runs that arrive after the rule is created. A backfill starts
              only when the rule is created.

          code_evaluators: An inline code evaluator for the rule, as a list of one item with code and
              language (python or javascript).

          create_alignment_queue: Whether to create an annotation queue for aligning the evaluator with human
              judgments. Needs an LLM evaluator.

          dataset_id: ID of the dataset whose experiment runs the rule processes. Set exactly one of
              session_id and dataset_id.

          evaluator_id: ID of an existing evaluator to attach to the rule, instead of an inline
              evaluator.

          evaluator_version: Version of the evaluator format. Ignored on create, where the server picks the
              version; on update, unset keeps the stored version.

          evaluators: An inline LLM-as-judge evaluator for the rule, as a list of one item with a
              structured key (prompt, model, schema, variable_mapping). A rule has at most one
              evaluator across evaluators, code_evaluators and evaluator_id.

          extend_annotation_queue_trace_retention: Whether traces the rule adds to an annotation queue upgrade to extended
              retention. Unset means true, or false on a transient rule.

          extend_dataset_trace_retention: Whether traces the rule adds to a dataset upgrade to extended retention. Unset
              means false.

          extend_evaluator_trace_retention: Whether traces the evaluator scores upgrade to extended retention. Needs an
              evaluator; not allowed on dataset rules. On a project rule with an evaluator,
              omitting it turns it on.

          extend_only: Whether the rule upgrades matching traces to extended retention. With no
              evaluator or other action set, that is all it does.

          extend_webhook_trace_retention: Whether traces the rule sends to a webhook upgrade to extended retention. Unset
              means false.

          filter: Run filter in the LangSmith filter query language, for example eq(is_root,
              true). Only runs that match are processed. Empty matches every run.

          group_by: Process whole threads (thread_id) or agent trajectories (trajectory_id) instead
              of each run. Unset processes each run. Ignored on dataset rules.

          include_extended_stats: Whether to give the evaluator and webhooks per-type token and cost details for
              each run. Not for thread or trajectory rules.

          is_enabled: Whether the rule processes new runs. A disabled rule does nothing.

          is_tracing_disabled: Whether to skip tracing the evaluator's own runs. Set to false to record each
              evaluation as a trace.

          num_few_shot_examples: How many examples from the corrections dataset to include in the evaluator
              prompt. Used with use_corrections_dataset.

          session_id: ID of the tracing project whose runs the rule processes. Set exactly one of
              session_id and dataset_id.

          spend_limit: Model spend cap for the rule's evaluator, with limit_usd and window (weekly).

          thread_filter: Filter applied to threads. Only for rules with group_by set to thread_id or
              trajectory_id.

          trace_filter: Filter applied to the root run of each run's trace. Only runs whose trace root
              matches are processed.

          tracer_session_issue_id: ID of an issue in the project that this rule's evaluator was created for.
              Records the evaluator on the issue. Needs session_id.

          transient: Whether the rule is a one-off backfill, deleted once it has processed the runs
              up to its creation time.

          tree_filter: Filter applied to the other runs in each run's trace. Only runs whose trace
              contains a matching run are processed.

          use_corrections_dataset: Whether to store human corrections of the evaluator's feedback in a corrections
              dataset and use them as few-shot examples. Needs an LLM evaluator with a single
              feedback key.

          webhooks: Webhooks to POST matching runs to, each with a url and optional headers.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/v1/runs/rules",
            body=await async_maybe_transform(
                {
                    "display_name": display_name,
                    "sampling_rate": sampling_rate,
                    "add_to_annotation_queue_id": add_to_annotation_queue_id,
                    "add_to_dataset_id": add_to_dataset_id,
                    "add_to_dataset_prefer_correction": add_to_dataset_prefer_correction,
                    "alerts": alerts,
                    "backfill_from": backfill_from,
                    "code_evaluators": code_evaluators,
                    "create_alignment_queue": create_alignment_queue,
                    "dataset_id": dataset_id,
                    "evaluator_id": evaluator_id,
                    "evaluator_version": evaluator_version,
                    "evaluators": evaluators,
                    "extend_annotation_queue_trace_retention": extend_annotation_queue_trace_retention,
                    "extend_dataset_trace_retention": extend_dataset_trace_retention,
                    "extend_evaluator_trace_retention": extend_evaluator_trace_retention,
                    "extend_only": extend_only,
                    "extend_webhook_trace_retention": extend_webhook_trace_retention,
                    "filter": filter,
                    "group_by": group_by,
                    "include_extended_stats": include_extended_stats,
                    "is_enabled": is_enabled,
                    "is_tracing_disabled": is_tracing_disabled,
                    "num_few_shot_examples": num_few_shot_examples,
                    "session_id": session_id,
                    "spend_limit": spend_limit,
                    "thread_filter": thread_filter,
                    "trace_filter": trace_filter,
                    "tracer_session_issue_id": tracer_session_issue_id,
                    "transient": transient,
                    "tree_filter": tree_filter,
                    "use_corrections_dataset": use_corrections_dataset,
                    "webhooks": webhooks,
                },
                evaluator_create_rule_params.EvaluatorCreateRuleParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Evaluator,
        )

    async def create_trajectory_model(
        self,
        *,
        display_name: str,
        questions: Dict[str, evaluator_create_trajectory_model_params.Questions],
        session_id: str,
        filter: Optional[str] | Omit = omit,
        sampling_rate: float | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Evaluator:
        """
        Create a raven-1 trajectory model evaluator from its questions, and attach it to
        a project to evaluate each thread's trajectory once the thread goes idle. Each
        question's key becomes a feedback key. Requires an organization admin to turn on
        raven-1.

        Args:
          display_name: The evaluator's name.

          questions: The questions, keyed by feedback key, in the order to ask them. Choice questions
              take up to 16 options.

          session_id: The tracing project whose threads to evaluate.

          filter: Only evaluate threads whose runs match this filter.

          sampling_rate: The fraction of threads to evaluate.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/v1/runs/rules/trajectory-models",
            body=await async_maybe_transform(
                {
                    "display_name": display_name,
                    "questions": questions,
                    "session_id": session_id,
                    "filter": filter,
                    "sampling_rate": sampling_rate,
                },
                evaluator_create_trajectory_model_params.EvaluatorCreateTrajectoryModelParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Evaluator,
        )

    def list_v2(
        self,
        *,
        id: SequenceNotStr[str] | Omit = omit,
        cursor: str | Omit = omit,
        dataset_id: str | Omit = omit,
        evaluator_id: str | Omit = omit,
        include_backfill_progress: bool | Omit = omit,
        name_contains: str | Omit = omit,
        page_size: int | Omit = omit,
        project_id: str | Omit = omit,
        tag_value_id: SequenceNotStr[str] | Omit = omit,
        type: Literal["PROJECT", "DATASET"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Rule, AsyncItemsCursorGetPagination[Rule]]:
        """List workspace rules in descending updated_at and id order.

        Filters combine with
        AND. Pass next_cursor unchanged with the same filters to continue; concurrent
        changes can affect later pages.

        Args:
          id: Rule UUIDs

          cursor: Cursor from the previous page

          dataset_id: Source dataset UUID

          evaluator_id: Linked evaluator UUID

          include_backfill_progress: Include backfill progress

          name_contains: Case-insensitive display-name pattern

          page_size: Page size

          project_id: Source project UUID

          tag_value_id: Source must have every tag UUID

          type: Rule source type

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/v2/runs/rules",
            page=AsyncItemsCursorGetPagination[Rule],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "id": id,
                        "cursor": cursor,
                        "dataset_id": dataset_id,
                        "evaluator_id": evaluator_id,
                        "include_backfill_progress": include_backfill_progress,
                        "name_contains": name_contains,
                        "page_size": page_size,
                        "project_id": project_id,
                        "tag_value_id": tag_value_id,
                        "type": type,
                    },
                    evaluator_list_v2_params.EvaluatorListV2Params,
                ),
            ),
            model=Rule,
        )


class EvaluatorsResourceWithRawResponse:
    def __init__(self, evaluators: EvaluatorsResource) -> None:
        self._evaluators = evaluators

        self.list = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                evaluators.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.create_decision_model = to_raw_response_wrapper(
            evaluators.create_decision_model,
        )
        self.create_rule = to_raw_response_wrapper(
            evaluators.create_rule,
        )
        self.create_trajectory_model = to_raw_response_wrapper(
            evaluators.create_trajectory_model,
        )
        self.list_v2 = to_raw_response_wrapper(
            evaluators.list_v2,
        )


class AsyncEvaluatorsResourceWithRawResponse:
    def __init__(self, evaluators: AsyncEvaluatorsResource) -> None:
        self._evaluators = evaluators

        self.list = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                evaluators.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.create_decision_model = async_to_raw_response_wrapper(
            evaluators.create_decision_model,
        )
        self.create_rule = async_to_raw_response_wrapper(
            evaluators.create_rule,
        )
        self.create_trajectory_model = async_to_raw_response_wrapper(
            evaluators.create_trajectory_model,
        )
        self.list_v2 = async_to_raw_response_wrapper(
            evaluators.list_v2,
        )


class EvaluatorsResourceWithStreamingResponse:
    def __init__(self, evaluators: EvaluatorsResource) -> None:
        self._evaluators = evaluators

        self.list = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                evaluators.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.create_decision_model = to_streamed_response_wrapper(
            evaluators.create_decision_model,
        )
        self.create_rule = to_streamed_response_wrapper(
            evaluators.create_rule,
        )
        self.create_trajectory_model = to_streamed_response_wrapper(
            evaluators.create_trajectory_model,
        )
        self.list_v2 = to_streamed_response_wrapper(
            evaluators.list_v2,
        )


class AsyncEvaluatorsResourceWithStreamingResponse:
    def __init__(self, evaluators: AsyncEvaluatorsResource) -> None:
        self._evaluators = evaluators

        self.list = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                evaluators.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.create_decision_model = async_to_streamed_response_wrapper(
            evaluators.create_decision_model,
        )
        self.create_rule = async_to_streamed_response_wrapper(
            evaluators.create_rule,
        )
        self.create_trajectory_model = async_to_streamed_response_wrapper(
            evaluators.create_trajectory_model,
        )
        self.list_v2 = async_to_streamed_response_wrapper(
            evaluators.list_v2,
        )
