# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["TenantListParams"]


class TenantListParams(TypedDict, total=False):
    cursor: str
    """Opaque pagination cursor returned by a prior response"""

    page_size: int
    """Items per page (default 20, max 20)"""
