# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from ..._types import SequenceNotStr

__all__ = ["MemberAddParams"]


class MemberAddParams(TypedDict, total=False):
    identity_ids: Required[SequenceNotStr[str]]
    """IdentityIDs are the organization identities of the users to add."""
