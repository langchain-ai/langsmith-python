# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["ThreadCreateResponse", "Sandbox"]


class Sandbox(BaseModel):
    sandbox_slug: str

    scope: Literal["agent", "thread"]

    status: Literal["provisioning", "ready", "failed", "stopped", "deleting"]


class ThreadCreateResponse(BaseModel):
    id: Optional[str] = None

    agent_id: Optional[str] = None

    created_at: Optional[datetime] = None

    metadata: Optional[Dict[str, object]] = None

    sandbox: Optional[Sandbox] = None

    status: Optional[Literal["idle", "busy", "interrupted", "error"]] = None

    updated_at: Optional[datetime] = None
