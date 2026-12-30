# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["UserCreateParams"]


class UserCreateParams(TypedDict, total=False):
    user_id: Required[str]
    """The user's ID, as sent in metadata.user_id on runs."""

    traits: object
    """Traits to store, such as name and email. Defaults to an empty object."""
