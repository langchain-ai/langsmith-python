# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime
from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["UserQueryParams"]


class UserQueryParams(TypedDict, total=False):
    project_id: Required[str]
    """ID of the tracing project whose users to query."""

    cursor: str
    """
    Opaque cursor from a previous response's next_cursor; omit for the first page.
    The activity window stays fixed, but activity that changes between pages can
    cause skipped or repeated users. Maximum encoded length is 65536 bytes.
    """

    filter: str
    """
    LangSmith filter expression evaluated against each finished root run; only
    matching root runs count toward a user, and users with no matching root run are
    not returned. For example: status:error. See
    https://docs.langchain.com/langsmith/filter-traces#query-syntax for syntax.
    """

    max_start_time: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Exclusive upper bound on root run start time, in RFC 3339 format.

    Defaults to the current time on the first page; continuation pages keep the
    original window.
    """

    min_start_time: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Inclusive lower bound on root run start time, in RFC 3339 format.

    Defaults to seven days before max_start_time. The window must not exceed 31
    days.
    """

    page_size: int
    """Number of users per page, from 1 to 100.

    Defaults to 20. Changing it between pages keeps the cursor's position and
    activity window.
    """

    stats_wait_ms: int
    """Milliseconds to wait for user statistics, from 1 to 60000.

    When the limit passes, users are returned with stats_status=pending and null
    statistics. To get them, query again with the same project_id, filters,
    min_start_time and max_start_time; set max_start_time explicitly, because it
    otherwise defaults to the current time and the window moves. Omit to wait for
    statistics until the request deadline.
    """

    trace_filter: str
    """
    LangSmith filter expression that restricts the traces used to find users and
    compute their statistics. Project and trace access restrictions always apply.
    """
