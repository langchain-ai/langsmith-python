# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["CommandHistory"]


class CommandHistory(BaseModel):
    id: Optional[str] = None

    command: Optional[str] = None

    duration_ms: Optional[int] = None

    exit_code: Optional[int] = None

    finished_at: Optional[datetime] = None

    is_command_truncated: Optional[bool] = None

    is_pty: Optional[bool] = None

    match_sources: Optional[List[Literal["COMMAND", "STDOUT", "STDERR"]]] = None

    output_capture: Optional[Literal["NOT_CAPTURED", "PARTIAL", "COMPLETE"]] = None

    started_at: Optional[datetime] = None

    status: Optional[Literal["RUNNING", "SUCCEEDED", "FAILED", "UNKNOWN"]] = None

    stderr_size_bytes: Optional[int] = None

    stderr_truncated_bytes: Optional[int] = None

    stdout_size_bytes: Optional[int] = None

    stdout_truncated_bytes: Optional[int] = None

    transport: Optional[Literal["HTTP", "SSE", "WEBSOCKET"]] = None
