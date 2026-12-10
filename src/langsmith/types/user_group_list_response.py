# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["UserGroupListResponse"]


class UserGroupListResponse(BaseModel):
    id: str

    created_at: str

    description: str

    idp_sync_enabled: bool

    name: str

    organization_id: str

    updated_at: str

    idp_group_name: Optional[str] = None

    parent_user_group_id: Optional[str] = None
    """
    ParentUserGroupID is the organization-wide user group a workspace user group
    belongs to. It is omitted for organization-wide user groups.
    """

    role_id: Optional[str] = None
    """
    RoleID is the role an organization scoped user group is granted in the workspace
    given by the workspace_id filter. It is omitted otherwise.
    """

    role_name: Optional[str] = None
    """RoleName is the display name of RoleID."""

    workspace_id: Optional[str] = None
    """WorkspaceID is the workspace the user group belongs to.

    It is omitted for organization-wide user groups.
    """
