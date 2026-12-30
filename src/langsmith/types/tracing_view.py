# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from .._models import BaseModel

__all__ = ["TracingView"]


class TracingView(BaseModel):
    id: str

    agent_id: Optional[str] = None
    """Owning agent ID. Null for workspace views."""

    compiled: str

    created_at: datetime

    name: str

    runtime_version: int

    source: str

    updated_at: datetime
