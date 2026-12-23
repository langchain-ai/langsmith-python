# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["TracingViewListParams"]


class TracingViewListParams(TypedDict, total=False):
    agent_id: str
    """Agent ID. Omit to use the workspace."""

    cursor: str
    """Cursor returned by the previous page. Use the same workspace and agent scope."""

    page_size: int
    """Maximum number of tracing views per page."""
