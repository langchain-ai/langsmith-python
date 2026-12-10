# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["WorkspaceUpdateParams"]


class WorkspaceUpdateParams(TypedDict, total=False):
    user_group_id: Required[str]

    role_id: Required[str]
    """
    RoleID is a workspace role: a built-in one, or a custom one in this
    organization.
    """
