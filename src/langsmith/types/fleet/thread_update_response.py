# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from ..._models import BaseModel

__all__ = ["ThreadUpdateResponse", "Metadata"]


class Metadata(BaseModel):
    is_pinned: Optional[bool] = None
    """Whether the thread is pinned."""

    is_test_run: Optional[bool] = None
    """Whether the thread is a test run."""

    read_status: Optional[bool] = None
    """Whether the thread has been read."""

    sandbox_recreated_at: Optional[datetime] = None
    """When the thread's sandbox was last recreated."""


class ThreadUpdateResponse(BaseModel):
    id: Optional[str] = None

    agent_id: Optional[str] = None

    created_at: Optional[datetime] = None

    metadata: Optional[Metadata] = None

    title: Optional[str] = None

    updated_at: Optional[datetime] = None
