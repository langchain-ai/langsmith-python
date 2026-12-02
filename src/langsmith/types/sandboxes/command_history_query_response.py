# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel
from .command_history import CommandHistory

__all__ = ["CommandHistoryQueryResponse"]


class CommandHistoryQueryResponse(BaseModel):
    items: Optional[List[CommandHistory]] = None

    next_cursor: Optional[str] = None

    tail_cursor: Optional[str] = None

    tail_overflow: Optional[bool] = None
