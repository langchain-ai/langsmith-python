# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["UserGroupWorkspaceGrant"]


class UserGroupWorkspaceGrant(BaseModel):
    created_at: str

    role_id: str

    role_name: str

    updated_at: str

    workspace_id: str
