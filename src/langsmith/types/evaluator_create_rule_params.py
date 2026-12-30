# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from datetime import datetime
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo
from .evaluator_webhook_param import EvaluatorWebhookParam
from .evaluator_top_level_param import EvaluatorTopLevelParam
from .code_evaluator_top_level_param import CodeEvaluatorTopLevelParam
from .evaluator_pagerduty_alert_param import EvaluatorPagerdutyAlertParam

__all__ = ["EvaluatorCreateRuleParams", "SpendLimit"]


class EvaluatorCreateRuleParams(TypedDict, total=False):
    display_name: Required[str]
    """Name of the rule."""

    sampling_rate: Required[float]
    """Fraction of matching runs the rule processes, from 0 to 1.

    1 processes every matching run; 0 processes none.
    """

    add_to_annotation_queue_id: Optional[str]
    """ID of an annotation queue to add matching runs to."""

    add_to_dataset_id: Optional[str]
    """ID of a dataset to add matching runs to as examples."""

    add_to_dataset_prefer_correction: bool
    """
    Whether examples added to add_to_dataset_id use a run's corrected output when it
    has one. Needs add_to_dataset_id.
    """

    alerts: Optional[Iterable[EvaluatorPagerdutyAlertParam]]
    """No longer supported. A non-empty list is rejected."""

    backfill_from: Annotated[Union[str, datetime, None], PropertyInfo(format="iso8601")]
    """Start time (RFC 3339) of a one-time backfill over runs that already exist.

    Unset processes only runs that arrive after the rule is created. A backfill
    starts only when the rule is created.
    """

    code_evaluators: Optional[Iterable[CodeEvaluatorTopLevelParam]]
    """
    An inline code evaluator for the rule, as a list of one item with code and
    language (python or javascript).
    """

    create_alignment_queue: bool
    """
    Whether to create an annotation queue for aligning the evaluator with human
    judgments. Needs an LLM evaluator.
    """

    dataset_id: Optional[str]
    """ID of the dataset whose experiment runs the rule processes.

    Set exactly one of session_id and dataset_id.
    """

    evaluator_id: Optional[str]
    """
    ID of an existing evaluator to attach to the rule, instead of an inline
    evaluator.
    """

    evaluator_version: Optional[int]
    """Version of the evaluator format.

    Ignored on create, where the server picks the version; on update, unset keeps
    the stored version.
    """

    evaluators: Optional[Iterable[EvaluatorTopLevelParam]]
    """
    An inline LLM-as-judge evaluator for the rule, as a list of one item with a
    structured key (prompt, model, schema, variable_mapping). A rule has at most one
    evaluator across evaluators, code_evaluators and evaluator_id.
    """

    extend_annotation_queue_trace_retention: Optional[bool]
    """
    Whether traces the rule adds to an annotation queue upgrade to extended
    retention. Unset means true, or false on a transient rule.
    """

    extend_dataset_trace_retention: Optional[bool]
    """Whether traces the rule adds to a dataset upgrade to extended retention.

    Unset means false.
    """

    extend_evaluator_trace_retention: bool
    """Whether traces the evaluator scores upgrade to extended retention.

    Needs an evaluator; not allowed on dataset rules. On a project rule with an
    evaluator, omitting it turns it on.
    """

    extend_only: bool
    """Whether the rule upgrades matching traces to extended retention.

    With no evaluator or other action set, that is all it does.
    """

    extend_webhook_trace_retention: Optional[bool]
    """Whether traces the rule sends to a webhook upgrade to extended retention.

    Unset means false.
    """

    filter: Optional[str]
    """Run filter in the LangSmith filter query language, for example eq(is_root,
    true).

    Only runs that match are processed. Empty matches every run.
    """

    group_by: Optional[Literal["thread_id", "trajectory_id"]]
    """
    Process whole threads (thread_id) or agent trajectories (trajectory_id) instead
    of each run. Unset processes each run. Ignored on dataset rules.
    """

    include_extended_stats: bool
    """
    Whether to give the evaluator and webhooks per-type token and cost details for
    each run. Not for thread or trajectory rules.
    """

    is_enabled: bool
    """Whether the rule processes new runs. A disabled rule does nothing."""

    is_tracing_disabled: bool
    """Whether to skip tracing the evaluator's own runs.

    Set to false to record each evaluation as a trace.
    """

    num_few_shot_examples: Optional[int]
    """
    How many examples from the corrections dataset to include in the evaluator
    prompt. Used with use_corrections_dataset.
    """

    session_id: Optional[str]
    """ID of the tracing project whose runs the rule processes.

    Set exactly one of session_id and dataset_id.
    """

    spend_limit: Optional[SpendLimit]
    """Model spend cap for the rule's evaluator, with limit_usd and window (weekly)."""

    thread_filter: Optional[str]
    """Filter applied to threads.

    Only for rules with group_by set to thread_id or trajectory_id.
    """

    trace_filter: Optional[str]
    """Filter applied to the root run of each run's trace.

    Only runs whose trace root matches are processed.
    """

    tracer_session_issue_id: Optional[str]
    """ID of an issue in the project that this rule's evaluator was created for.

    Records the evaluator on the issue. Needs session_id.
    """

    transient: bool
    """
    Whether the rule is a one-off backfill, deleted once it has processed the runs
    up to its creation time.
    """

    tree_filter: Optional[str]
    """Filter applied to the other runs in each run's trace.

    Only runs whose trace contains a matching run are processed.
    """

    use_corrections_dataset: bool
    """
    Whether to store human corrections of the evaluator's feedback in a corrections
    dataset and use them as few-shot examples. Needs an LLM evaluator with a single
    feedback key.
    """

    webhooks: Optional[Iterable[EvaluatorWebhookParam]]
    """Webhooks to POST matching runs to, each with a url and optional headers."""


class SpendLimit(TypedDict, total=False):
    """Model spend cap for the rule's evaluator, with limit_usd and window (weekly)."""

    limit_usd: Required[Union[float, str]]

    window: Required[Literal["weekly"]]
