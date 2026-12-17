# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional
from typing_extensions import Required, TypedDict

__all__ = ["EvaluatorWebhookParam"]


class EvaluatorWebhookParam(TypedDict, total=False):
    url: Required[str]

    headers: Optional[Dict[str, str]]
