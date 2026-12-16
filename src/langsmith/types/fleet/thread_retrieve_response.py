# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["ThreadRetrieveResponse", "Agent", "Sandbox"]


class Agent(BaseModel):
    id: Optional[str] = None

    name: Optional[str] = None


class Sandbox(BaseModel):
    sandbox_slug: str

    scope: Literal["agent", "thread"]

    status: Literal["provisioning", "ready", "failed", "stopped", "deleting"]


class ThreadRetrieveResponse(BaseModel):
    id: Optional[str] = None

    agent: Optional[Agent] = None

    agent_id: Optional[str] = None

    config: Optional[Dict[str, object]] = None
    """Run configuration captured on the thread's latest checkpoint."""

    created_at: Optional[datetime] = None

    error: Optional[object] = None
    """Details of the last run's failure, if any."""

    has_interrupts: Optional[bool] = None
    """True when the thread has interrupts awaiting resolution."""

    interrupts: Optional[Dict[str, object]] = None
    """
    Pending interrupts, keyed by interrupt ID (each ID maps to an array of
    Interrupt). Each Interrupt.value is agent-defined and polymorphic — branch on
    its shape: the built-in agents emit InterruptToolApproval or InterruptAuth (the
    latter may also arrive as an array), custom graphs may emit any JSON. Resume
    with a run carrying `command.resume`. See the Interrupts section of the API
    overview. Typed as an open object because the value shape is agent-defined.
    """

    metadata: Optional[Dict[str, object]] = None

    sandbox: Optional[Sandbox] = None

    state_too_large: Optional[bool] = None
    """
    True when the thread's stored state exceeded the size this API relays in a
    single response. The thread itself is still complete; other calls on it —
    update, bulk-modify — will fail, so treat the thread as read-only.
    """

    state_updated_at: Optional[datetime] = None
    """When the thread's state last changed; null until the thread has run."""

    status: Optional[Literal["idle", "busy", "interrupted", "error"]] = None

    thread_id: Optional[str] = None

    title: Optional[str] = None

    updated_at: Optional[datetime] = None

    values: Optional[Dict[str, object]] = None
    """Current thread state.

    For chat agents this holds `messages`; the agent's latest reply is the last
    entry. Shape mirrors RunOutput.
    """
