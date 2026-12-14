# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from typing_extensions import Literal, Required, TypedDict

from .._types import SequenceNotStr

__all__ = ["EvaluatorCreateTrajectoryModelParams", "Questions"]


class EvaluatorCreateTrajectoryModelParams(TypedDict, total=False):
    display_name: Required[str]
    """The evaluator's name."""

    questions: Required[Dict[str, Questions]]
    """The questions, keyed by feedback key, in the order to ask them.

    Choice questions take up to 16 options.
    """

    session_id: Required[str]
    """The tracing project whose threads to evaluate."""

    filter: Optional[str]
    """Only evaluate threads whose runs match this filter."""

    sampling_rate: float
    """The fraction of threads to evaluate."""


class Questions(TypedDict, total=False):
    """A question a decision model answers about each run."""

    instructions: Required[str]

    type: Required[Literal["noul", "choice", "score"]]
    """noul: a yes/no question scored 0 to 1.

    choice: one of the options. score: one of the levels, scored by position.
    """

    levels: Optional[SequenceNotStr[str]]
    """2 to 10 level names, lowest first. score only."""

    no: Optional[str]
    """What a no answer means. noul only; set both yes and no, or neither."""

    options: Union[SequenceNotStr[str], Dict[str, Optional[str]], None]
    """2 to 255 option names, or names mapped to descriptions. choice only."""

    yes: Optional[str]
    """What a yes answer means. noul only; set both yes and no, or neither."""
