# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["UserGroupCreateParams"]


class UserGroupCreateParams(TypedDict, total=False):
    name: Required[str]
    """Name of the user group.

    It must be unique among the organization's organization-wide user groups.
    """

    description: str
    """Description of the user group. Defaults to empty."""

    parent_user_group_id: str
    """Rejected with 400 for the same reason as workspace_id."""

    workspace_id: str
    """
    Rejected with 400, so a request for a workspace user group does not create an
    organization-wide user group. Granting a user group a workspace creates its
    workspace user group.
    """
