# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["ViewListParams"]


class ViewListParams(TypedDict, total=False):
    cursor: str
    """next_cursor from the previous page. Omit for the first page."""

    page_size: int
    """Views per page, 1 to 100. Defaults to 20."""

    type: Literal["runs", "threads", "single_run"]
    """Only views of this type: runs, threads or single_run. All types when omitted."""
