# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["AccessPolicyAttachParams"]


class AccessPolicyAttachParams(TypedDict, total=False):
    access_policy_id: Required[str]
    """AccessPolicyID is an existing access policy in this organization.

    Attaching one that is already attached returns it with 200.
    """

    workspace_id: str
    """WorkspaceID limits an organization-wide user group's policy to one workspace.

    Omit it to apply the policy in every workspace the user group has access to. A
    workspace user group's policy always applies in the user group's workspace, so
    this must be omitted or match it.
    """
