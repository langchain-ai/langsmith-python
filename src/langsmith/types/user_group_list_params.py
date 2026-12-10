# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["UserGroupListParams"]


class UserGroupListParams(TypedDict, total=False):
    cursor: str
    """Where to resume, taken from the previous page"""

    identity_id: str
    """Only return user groups this organization identity is a direct member of"""

    page_size: int
    """User Groups per page"""

    parent_user_group_id: str
    """Only return workspace user groups under this organization-wide user group"""

    workspace_id: str
    """Only return user groups that belong to or are granted into this workspace"""
