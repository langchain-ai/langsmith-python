# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime
from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["ItemListParams"]


class ItemListParams(TypedDict, total=False):
    status: Required[Literal["open", "waiting_on_others", "needs_my_review", "needs_others_review", "archived"]]
    """
    Review section: open, waiting_on_others, needs_my_review, needs_others_review,
    or archived
    """

    agreement: Literal["disagreed"]
    """Only completed items whose reviewers disagreed on at least one rubric key.

    Returns 501 unless multi-reviewer queues are on for the workspace. Requires
    status=archived
    """

    cursor: str
    """Opaque pagination cursor"""

    direction: Literal["forward", "backward"]
    """Pagination direction. backward without a cursor starts from the end of the list"""

    has_unresolved_keys: bool
    """true: only completed items with a disagreed rubric key that has no final answer.

    false: every other completed item. Returns 501 unless multi-reviewer queues are
    on for the workspace. Requires status=archived
    """

    item_type: Literal["RUN", "THREAD"]
    """Filter to RUN or THREAD"""

    max_start_time: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Only items whose trace start time is at or before this timestamp.

    Omit or send the zero time for no bound
    """

    min_start_time: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Only items whose trace start time is at or after this timestamp.

    Omit or send the zero time for no bound
    """

    page_size: int
    """Page size (max 100)"""

    source_rule_id: str
    """Only items added by this automation rule"""
