# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from ..._models import BaseModel
from .network_activity import NetworkActivity

__all__ = ["NetworkLogQueryResponse", "Coverage"]


class Coverage(BaseModel):
    acknowledged_dropped: Optional[str] = None
    """This is persisted loss disposition only, not every missing observation."""

    reason: Optional[str] = None

    registered_sources: Optional[List[str]] = None
    """Registration does not establish that a source is healthy or complete."""

    retention_truncated: Optional[bool] = None

    state: Optional[str] = None


class NetworkLogQueryResponse(BaseModel):
    coverage: Optional[Coverage] = None

    items: Optional[List[NetworkActivity]] = None

    next_cursor: Optional[str] = None

    snapshot_at: Optional[datetime] = None

    tail_cursor: Optional[str] = None

    tail_overflow: Optional[bool] = None
