# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["ThreadListResponse", "Agent", "LastMessage"]


class Agent(BaseModel):
    id: Optional[str] = None

    name: Optional[str] = None


class LastMessage(BaseModel):
    """
    Most recent AI message preview, sourced from
    metadata.last_message_preview (written by ThreadMetadataMiddleware at
    the end of each turn). Nil when no preview has been written yet.
    """

    content: Optional[str] = None

    type: Optional[Literal["human", "ai", "system", "tool"]] = None


class ThreadListResponse(BaseModel):
    id: Optional[str] = None

    agent: Optional[Agent] = None

    agent_id: Optional[str] = None

    created_at: Optional[datetime] = None

    has_interrupts: Optional[bool] = None
    """True when the thread has interrupts awaiting resolution."""

    last_message: Optional[LastMessage] = None
    """
    Most recent AI message preview, sourced from metadata.last_message_preview
    (written by ThreadMetadataMiddleware at the end of each turn). Nil when no
    preview has been written yet.
    """

    metadata: Optional[Dict[str, object]] = None

    state_updated_at: Optional[datetime] = None

    status: Optional[Literal["idle", "busy", "interrupted", "error"]] = None

    title: Optional[str] = None

    updated_at: Optional[datetime] = None
