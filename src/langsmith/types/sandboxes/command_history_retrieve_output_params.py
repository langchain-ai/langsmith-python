# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["CommandHistoryRetrieveOutputParams"]


class CommandHistoryRetrieveOutputParams(TypedDict, total=False):
    sandbox_id: Required[str]

    cursor: str
    """Output continuation cursor; omit to start at the beginning"""

    max_bytes_per_stream: int
    """Maximum bytes returned per stream"""

    max_events_per_stream: int
    """Maximum timing spans per stream"""
