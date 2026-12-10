# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["AccessPolicyDeleteParams"]


class AccessPolicyDeleteParams(TypedDict, total=False):
    user_group_id: Required[str]

    workspace_id: str
    """Workspace the policy was attached in"""
