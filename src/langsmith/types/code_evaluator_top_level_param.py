# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, Required, TypedDict

__all__ = ["CodeEvaluatorTopLevelParam"]


class CodeEvaluatorTopLevelParam(TypedDict, total=False):
    code: Required[str]

    advanced_features_enabled: bool

    code_evaluator_input: Optional[
        Literal["thread", "all_messages", "human_ai_pairs", "first_human_last_ai", "trajectory"]
    ]
    """Input provided to a code evaluator."""

    language: Optional[Literal["python", "javascript"]]

    require_attachments: bool
