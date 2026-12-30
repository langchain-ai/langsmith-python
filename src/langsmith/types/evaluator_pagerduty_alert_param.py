# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, Required, TypedDict

__all__ = ["EvaluatorPagerdutyAlertParam"]


class EvaluatorPagerdutyAlertParam(TypedDict, total=False):
    routing_key: Required[str]

    severity: Optional[Literal["critical", "warning", "error", "info"]]
    """Enum for severity."""

    summary: Optional[str]

    type: Optional[Literal["pagerduty"]]
    """Enum for alert types."""
