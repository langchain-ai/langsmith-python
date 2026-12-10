# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["WorkspaceCreateParams"]


class WorkspaceCreateParams(TypedDict, total=False):
    role_id: Required[str]
    """
    RoleID is a workspace role: a built-in one, or a custom one in this
    organization.
    """

    workspace_id: Required[str]
    """
    WorkspaceID is a workspace in this organization that the user group has no
    access to yet.
    """
