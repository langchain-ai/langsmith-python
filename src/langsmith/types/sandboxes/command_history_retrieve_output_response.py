# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["CommandHistoryRetrieveOutputResponse", "Stderr", "StderrEvent", "Stdout", "StdoutEvent"]


class StderrEvent(BaseModel):
    data_offset_bytes: Optional[int] = None

    size_bytes: Optional[int] = None

    stream: Optional[Literal["STDOUT", "STDERR"]] = None

    timestamp_micros: Optional[int] = None


class Stderr(BaseModel):
    data: Optional[str] = None

    data_offset_bytes: Optional[int] = None

    events: Optional[List[StderrEvent]] = None

    is_eof: Optional[bool] = None

    is_truncated: Optional[bool] = None

    next_offset_bytes: Optional[int] = None

    requested_offset_bytes: Optional[int] = None

    total_size_bytes: Optional[int] = None


class StdoutEvent(BaseModel):
    data_offset_bytes: Optional[int] = None

    size_bytes: Optional[int] = None

    stream: Optional[Literal["STDOUT", "STDERR"]] = None

    timestamp_micros: Optional[int] = None


class Stdout(BaseModel):
    data: Optional[str] = None

    data_offset_bytes: Optional[int] = None

    events: Optional[List[StdoutEvent]] = None

    is_eof: Optional[bool] = None

    is_truncated: Optional[bool] = None

    next_offset_bytes: Optional[int] = None

    requested_offset_bytes: Optional[int] = None

    total_size_bytes: Optional[int] = None


class CommandHistoryRetrieveOutputResponse(BaseModel):
    command_id: Optional[str] = None

    cursor: Optional[str] = None

    stderr: Optional[Stderr] = None

    stdout: Optional[Stdout] = None
