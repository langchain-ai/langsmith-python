# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Iterable, Optional
from typing_extensions import Required, TypedDict

__all__ = ["EvaluatorTopLevelParam", "Structured"]


class Structured(TypedDict, total=False):
    """Evaluator structured output schema."""

    hub_ref: Optional[str]

    model: Optional[Dict[str, object]]

    playground_settings_id: Optional[str]

    prompt: Optional[Iterable[Iterable[object]]]

    schema: Optional[Dict[str, object]]
    """Output schema for the evaluator's feedback.

    Not accepted for decision-model (TypeSafe or OpenAI Decisions) evaluators, whose
    schema comes from their questions.
    """

    template_format: Optional[str]

    variable_mapping: Optional[Dict[str, str]]


class EvaluatorTopLevelParam(TypedDict, total=False):
    structured: Required[Structured]
    """Evaluator structured output schema."""
