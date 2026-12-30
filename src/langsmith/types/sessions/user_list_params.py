# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["UserListParams"]


class UserListParams(TypedDict, total=False):
    cursor: str
    """next_cursor from the previous page"""

    page_size: int
    """Users per page"""

    user_id_prefix: str
    """Return only users whose user_id starts with this text"""
