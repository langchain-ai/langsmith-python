# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["UserGroupAccessPolicy"]


class UserGroupAccessPolicy(BaseModel):
    id: str

    attached_at: str

    description: str

    effect: Literal["allow", "deny"]

    name: str

    expires_at: Optional[datetime] = None
    """When the policy stops applying.

    Null means the policy never expires. A policy past its end time stays attached
    and listed, but no longer grants or denies access.
    """

    workspace_id: Optional[str] = None
    """WorkspaceID is the workspace the policy applies in.

    It is omitted when the policy applies in every workspace an organization-wide
    user group has access to.
    """
