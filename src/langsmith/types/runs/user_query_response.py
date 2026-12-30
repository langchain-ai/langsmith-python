# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["UserQueryResponse", "Item"]


class Item(BaseModel):
    error_count: Optional[int] = None
    """Number of finished root runs that failed.

    Null while statistics are pending, or when no error rate is available.
    """

    last_seen: datetime
    """Latest start time among matching root runs."""

    stats_status: Literal["pending", "ready"]
    """
    Whether statistics were returned: pending when none are available yet, or ready
    when they were returned. Ready statistics may still lag recent activity. Query
    again with the same activity window and filters to retrieve statistics that were
    pending.
    """

    trace_count: Optional[int] = None
    """Number of finished root runs; runs that have not finished are not counted.

    Null while statistics are pending.
    """

    user_id: str
    """
    Application-defined user identity from a root run's metadata.user_id, returned
    as a string. Values need not be UUIDs.
    """

    error_rate: Optional[float] = None
    """Fraction of finished root runs that failed, from 0 to 1.

    Omitted while statistics are pending or when the user has no finished root runs.
    """

    latency_p50_seconds: Optional[float] = None
    """Median latency of the user's root runs, in seconds.

    Omitted while statistics are pending or when unavailable.
    """

    latency_p99_seconds: Optional[float] = None
    """99th percentile latency of the user's root runs, in seconds.

    Omitted while statistics are pending or when unavailable.
    """

    total_cost: Optional[float] = None
    """Total cost in US dollars of the same runs as total_tokens.

    Omitted while statistics are pending or when unavailable.
    """

    total_tokens: Optional[int] = None
    """
    Total tokens of the window's runs that carry this user's metadata.user_id. That
    is not the total for the user's traces: a run tagged with a different user is
    not counted here, and an untagged run counts for no user at all. Omitted while
    statistics are pending.
    """


class UserQueryResponse(BaseModel):
    is_partial: bool
    """
    IsPartial is true when discovery reaches its work limit before filling the
    requested page. A full page can have is_partial=false and a non-null
    next_cursor. Always use next_cursor to determine whether to continue, including
    after an empty partial page. Available statistics for returned users cover the
    entire requested window. Missing statistics are indicated by each user's
    stats_status, not is_partial.
    """

    items: List[Item]
    """Users on this page, most recently active first."""

    next_cursor: Optional[str] = None
    """Cursor for the next page, or null when there are no more users."""
