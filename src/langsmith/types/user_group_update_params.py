# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["UserGroupUpdateParams"]


class UserGroupUpdateParams(TypedDict, total=False):
    description: Optional[str]
    """Description is cleared by null."""

    idp_group_name: Optional[str]
    """IdpGroupName is cleared by null. Workspace scoped user groups cannot have one."""

    idp_sync_enabled: bool
    """IdpSyncEnabled can be true only while the user group has an IdpGroupName."""

    name: str
    """Name is the new name.

    It must be unique among the organization's organization-wide user groups.
    """
