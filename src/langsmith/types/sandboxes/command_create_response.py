# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["CommandCreateResponse"]


class CommandCreateResponse(BaseModel):
    command_id: str
    """CommandID uniquely identifies the command within the sandbox."""

    created: bool
    """
    Created is true when a new process was started and false when an existing
    command_id was matched.
    """

    pid: int
    """PID is the process ID inside the sandbox."""

    started_at: datetime
    """StartedAt is when the command started."""

    status: Literal["RUNNING", "SUCCEEDED", "FAILED", "UNKNOWN"]
    """Status is RUNNING, SUCCEEDED, or FAILED."""

    exit_code: Optional[int] = None
    """ExitCode is set when the command has already exited."""
