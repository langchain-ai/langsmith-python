# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["RepoListParams"]


class RepoListParams(TypedDict, total=False):
    has_commits: Optional[bool]
    """When true, only repos with at least one published commit."""

    include_owners: bool
    """Include each repo's owners."""

    is_archived: Optional[Literal["true", "allow", "false"]]
    """
    true returns only archived repos, allow returns archived and active repos, and
    false (the default) only active ones.
    """

    is_public: Optional[Literal["true", "false"]]
    """true returns only public repos and false only private ones. Omit for both."""

    limit: int
    """Number of repos per page, 1 to 100. Defaults to 20."""

    offset: int
    """Number of repos to skip before the page starts."""

    query: Optional[str]
    """Search text matched against the repo handle, description and owner handle.

    An owner/repo value searches that owner's repos by name.
    """

    single_repo_type: Annotated[Optional[Literal["prompt", "file", "agent", "skill"]], PropertyInfo(alias="repo_type")]
    """Single repo type to include. Use repo_types to pass several."""

    repo_types: Optional[List[Literal["prompt", "file", "agent", "skill"]]]
    """Repo types to include: prompt, file, agent or skill. Defaults to prompt only."""

    sort_direction: Optional[Literal["asc", "desc"]]
    """Sort direction: asc or desc (the default)."""

    sort_field: Optional[Literal["num_likes", "num_downloads", "num_views", "updated_at", "relevance"]]
    """
    Field to sort by: num_likes (the default), num_downloads, num_views, updated_at
    or relevance.
    """

    source: Optional[Literal["internal", "external"]]
    """Only repos with this source: internal or external."""

    tag_value_id: Optional[SequenceNotStr[str]]
    """Only repos with these resource tag value IDs."""

    tags: Optional[SequenceNotStr[str]]
    """
    Only repos that have every one of these tags (the repo's tags field, not
    resource tags).
    """

    tenant_handle: Optional[str]
    """Only repos owned by the workspace with this handle.

    Ignored when tenant_id is set.
    """

    tenant_id: Optional[str]
    """Only repos owned by this workspace ID."""

    upstream_repo_handle: Optional[str]
    """Only repos forked from the repo with this handle."""

    upstream_repo_owner: Optional[str]
    """Owner handle of the repo given in upstream_repo_handle.

    Defaults to the current workspace.
    """

    with_latest_manifest: bool
    """Include each repo's latest commit manifest."""
