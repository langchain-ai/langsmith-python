# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

from .._types import SequenceNotStr

__all__ = ["ModelPriceListParams"]


class ModelPriceListParams(TypedDict, total=False):
    cursor: Optional[str]
    """`next_cursor` from the previous page. Treat as opaque."""

    model_config_id: Optional[SequenceNotStr[str]]
    """Only return the prices of these saved model configurations.

    Without it, prices that belong to a model configuration are left out.
    """

    page_size: int
    """Maximum number of entries to return."""
