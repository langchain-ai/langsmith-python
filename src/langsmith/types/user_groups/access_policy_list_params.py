# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["AccessPolicyListParams"]


class AccessPolicyListParams(TypedDict, total=False):
    cursor: str
    """Where to resume, taken from the previous page"""

    page_size: int
    """Access policies per page"""
