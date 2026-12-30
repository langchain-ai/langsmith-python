# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

from ..._types import SequenceNotStr

__all__ = ["AgentListParams"]


class AgentListParams(TypedDict, total=False):
    id: SequenceNotStr[str]
    """Return only these agents (up to 100).

    Repeat the parameter for each id. Unless `surface` or `is_archived` is also set,
    agents on every surface and in either archive state are returned.
    """

    audience: Literal["user", "tenant", "workspace_admin"]
    """Scope of agents to return.

    `user` (default) returns owned + directly-shared. `tenant` returns
    workspace-shared only. `workspace_admin` returns every agent in the workspace
    and requires `workspaces:resources:read-metadata` in addition to
    `fleet-agents:read`.
    """

    cursor: str
    """Opaque pagination cursor returned by the previous list call."""

    include: Literal["owner"]
    """Comma-separated relations to hydrate.

    `owner` resolves each item's `owner_id` into an `owner` object. Omitted by
    default to avoid overfetching. `files` is not available on the list endpoint.
    """

    is_archived: bool
    """Return only archived agents when `true`.

    Archived agents are excluded by default.
    """

    name: str
    """Case-insensitive substring filter on the agent name."""

    page_size: int
    """Items per page (1-100). Default 20."""

    sort_by: Literal["created_at", "updated_at", "name"]
    """Field to sort by."""

    sort_order: Literal["asc", "desc"]
    """Sort direction."""
