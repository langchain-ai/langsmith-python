# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..run import Run
from ..._models import BaseModel

__all__ = ["RunQueryResponse"]


class RunQueryResponse(BaseModel):
    next_cursor: Optional[str] = None
    """
    `next_cursor` is the opaque cursor for the next page, or null when no runs
    remain. A page can hold fewer than `page_size` runs while `next_cursor` is set,
    so stop only when `next_cursor` is null. An empty page always has a null
    `next_cursor`.
    """

    items: Optional[List[Run]] = None
    """`items` lists runs in the trace for the requested time window.

    Their order is unspecified; build the tree from `parent_run_id` and
    `dotted_order`.
    """
