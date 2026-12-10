# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["MemberListWorkspaceParams"]


class MemberListWorkspaceParams(TypedDict, total=False):
    cursor: str
    """Where to resume, taken from the previous page"""

    page_size: int
    """Members per page"""
