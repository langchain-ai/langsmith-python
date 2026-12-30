# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

from .._types import SequenceNotStr

__all__ = ["RepoUpdateParams"]


class RepoUpdateParams(TypedDict, total=False):
    owner: Required[str]
    """Handle of the workspace that owns the repo, or - for the current workspace."""

    description: Optional[str]
    """New description. Omitted fields keep their current value."""

    is_archived: Optional[bool]
    """Archive the repo (true) or restore it (false).

    Archived repos are hidden from lists by default.
    """

    is_public: Optional[bool]
    """Make the repo public or private.

    Changing it requires the prompts:make-public permission.
    """

    readme: Optional[str]
    """New markdown readme."""

    restricted_mode: Optional[bool]
    """Turn restricted mode on or off.

    Turning it on requires the prompts:tag permission; turning it off requires being
    an owner of the repo.
    """

    tags: Optional[SequenceNotStr[str]]
    """Labels for the repo, replacing the current list."""
