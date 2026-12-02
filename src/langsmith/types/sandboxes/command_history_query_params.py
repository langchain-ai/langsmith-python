# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from datetime import datetime
from typing_extensions import Literal, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["CommandHistoryQueryParams", "Filters"]


class CommandHistoryQueryParams(TypedDict, total=False):
    cursor: str

    filters: Filters

    page_size: int
    """Maximum commands per page."""

    since: str


class Filters(TypedDict, total=False):
    search_contains: str

    started_after: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]

    started_before: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]

    status: List[Literal["RUNNING", "SUCCEEDED", "FAILED", "UNKNOWN"]]

    transport: List[Literal["HTTP", "SSE", "WEBSOCKET"]]
