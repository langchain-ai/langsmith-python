# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["FilterView"]


class FilterView(BaseModel):
    id: str

    created_at: datetime

    display_name: str

    updated_at: datetime

    description: Optional[str] = None

    duration: Optional[str] = None

    end_time: Optional[datetime] = None

    filter_string: Optional[str] = None

    session_id: Optional[str] = None

    start_time: Optional[datetime] = None

    syntax_version: Optional[int] = None

    thread_filter_string: Optional[str] = None

    trace_filter_string: Optional[str] = None

    tree_filter_string: Optional[str] = None

    type: Optional[Literal["runs", "threads", "single_run"]] = None
