# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Iterable
from typing_extensions import Literal, Required, TypedDict

from ..._types import SequenceNotStr
from ..run_select_field import RunSelectField

__all__ = [
    "ExperimentRunQueryParams",
    "ExampleFilter",
    "ExampleFilterOutput",
    "ExampleFilterOutputKey",
    "ExampleFilterOutputValue",
    "Sort",
]


class ExperimentRunQueryParams(TypedDict, total=False):
    comparative_experiment_id: str
    """`comparative_experiment_id` scopes pairwise-annotation feedback (optional)."""

    cursor: str
    """`cursor` is the opaque string from a previous response's `next_cursor`.

    Absent for the first page.
    """

    example_filter: ExampleFilter
    """
    `example_filter` restricts the page to dataset examples whose reference outputs
    match all of its conditions, evaluated at the experiments' dataset version
    (optional). Examples without runs in the requested experiments are left out.
    Combined with `example_ids`, only examples in both are returned. Only the first
    1000 matching examples, by example ID, are used.
    """

    example_ids: SequenceNotStr[str]
    """
    `example_ids` optionally restricts the page to these dataset example UUIDs (max
    1000).
    """

    experiment_ids: SequenceNotStr[str]
    """`experiment_ids` lists the experiment (tracing session) UUIDs to query.

    Required, non-empty.
    """

    filters: Dict[str, SequenceNotStr[str]]
    """
    `filters` maps a project (session) UUID string to a list of filter expressions
    (optional).
    """

    page_size: int
    """`page_size` is the maximum number of examples to return.

    Defaults to 20, max 100.
    """

    selects: List[RunSelectField]
    """`selects` lists which run properties to include.

    Omitted => only `id`. Tokens mirror /v2/runs/query.
    """

    sort: Sort
    """`sort` controls feedback-score sorting (single project only)."""


class ExampleFilterOutputKey(TypedDict, total=False):
    """`key` matches the key path.

    A condition with only `key` keeps examples that
    have a matching key.
    """

    operator: Required[Literal["eq", "neq", "contains", "not_contains", "in"]]
    """
    `operator` is how the key path is compared with `value`: `eq` is the same path,
    `neq` a different path, `contains` and `not_contains` test whether the path
    contains `value`, and `in` is any of the paths in `value`.
    """

    value: Required[object]
    """
    `value` is a key path of 1 to 256 characters, such as `shouldDelegate` or
    `answer.text`. For `in`, it is an array of 1 to 100 key paths.
    """


class ExampleFilterOutputValue(TypedDict, total=False):
    """`value` matches the value text.

    `contains` keeps examples with a value that
    contains the text, under a matching key when `key` is given. `not_contains`
    keeps examples where no value contains the text; with `key`, the example
    must have a matching key and no value under it may contain the text, so
    `{"labels": ["sales", "support"]}` fails "labels does not contain support".
    """

    operator: Required[Literal["contains", "not_contains"]]
    """`operator` is `contains` or `not_contains`."""

    value: Required[str]
    """`value` is the text to look for, 1 to 512 characters.

    A string value is searched without its quotes; other values are searched as
    JSON, such as `true` or `42`.
    """


class ExampleFilterOutput(TypedDict, total=False):
    key: ExampleFilterOutputKey
    """`key` matches the key path.

    A condition with only `key` keeps examples that have a matching key.
    """

    value: ExampleFilterOutputValue
    """`value` matches the value text.

    `contains` keeps examples with a value that contains the text, under a matching
    key when `key` is given. `not_contains` keeps examples where no value contains
    the text; with `key`, the example must have a matching key and no value under it
    may contain the text, so `{"labels": ["sales", "support"]}` fails "labels does
    not contain support".
    """


class ExampleFilter(TypedDict, total=False):
    """
    `example_filter` restricts the page to dataset examples whose reference outputs
    match all of its conditions, evaluated at the experiments' dataset version
    (optional). Examples without runs in the requested experiments are left out.
    Combined with `example_ids`, only examples in both are returned. Only the first
    1000 matching examples, by example ID, are used.
    """

    outputs: Required[Iterable[ExampleFilterOutput]]
    """`outputs` lists 1 to 20 conditions on the example's reference outputs.

    An example is kept only when it matches all of them.
    """


class Sort(TypedDict, total=False):
    """`sort` controls feedback-score sorting (single project only)."""

    by: str
    """`by` is the feedback selector, e.g.

    `feedback.correctness` (the `feedback.` prefix is optional).
    """

    order: str
    """`order` is `ASC` or `DESC` (defaults to `DESC`)."""
