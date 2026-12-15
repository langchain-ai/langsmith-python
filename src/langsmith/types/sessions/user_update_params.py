# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["UserUpdateParams"]


class UserUpdateParams(TypedDict, total=False):
    session_id: Required[str]

    traits: Required[object]
    """Traits to merge into the stored traits. A key with a null value is removed."""
