# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, Required, TypedDict

from .._types import SequenceNotStr

__all__ = ["RepoCreateParams"]


class RepoCreateParams(TypedDict, total=False):
    is_public: Required[bool]
    """Whether anyone can read the repo.

    Public repos are refused when the organization disables public sharing.
    """

    repo_handle: Required[str]
    """
    Name of the repo, unique in the workspace: lowercase letters, digits, hyphens
    and underscores, starting with a letter.
    """

    description: Optional[str]
    """Short description of the repo."""

    readme: Optional[str]
    """Markdown readme shown on the repo page."""

    repo_type: Literal["prompt", "file", "agent", "skill"]
    """Kind of repo: prompt (the default), file, agent or skill."""

    restricted_mode: Optional[bool]
    """When true, only the repo's owners can manage its tags and owners or delete it.

    The creator becomes the first owner.
    """

    source: Optional[Literal["internal", "external"]]
    """Where the repo comes from: internal or external."""

    tag_value_ids: Optional[SequenceNotStr[str]]
    """IDs of resource tag values to apply to the new repo. At most 100."""

    tags: Optional[SequenceNotStr[str]]
    """Free-form labels stored on the repo, for example a use case or model."""
