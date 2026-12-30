# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, TypedDict

__all__ = ["ThreadListParams"]


class ThreadListParams(TypedDict, total=False):
    agent_id: str
    """Agent UUID. Omit to list the caller's threads across all their agents."""

    cursor: str
    """Opaque pagination cursor returned by the previous list call."""

    include: List[Literal["agent", "last_message"]]
    """Comma-separated relations to include.

    `agent` adds the current agent id and name. `last_message` is deprecated and
    accepted for backward compatibility; last_message is always returned when
    available.
    """

    is_pinned: bool
    """Filter by pinned state. Temporary; will be removed once pinning is first-class."""

    page_size: int
    """Items per page (1-100). Default 20."""

    status: Literal["idle", "busy", "interrupted", "error"]
    """Filter to a single thread status."""

    test_run: bool
    """Return test-run threads instead of non-test threads. Default false."""
