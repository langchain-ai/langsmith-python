# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable
from datetime import datetime
from typing_extensions import Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["NetworkLogQueryParams"]


class NetworkLogQueryParams(TypedDict, total=False):
    auth_verdicts: SequenceNotStr[str]

    cursor: str

    destination: str

    destination_ports: Iterable[int]

    directions: SequenceNotStr[str]

    from_: Annotated[Union[str, datetime], PropertyInfo(alias="from", format="iso8601")]

    http_statuses: Iterable[int]

    methods: SequenceNotStr[str]

    outcomes: SequenceNotStr[str]

    page_size: int
    """Maximum activities per page."""

    parent_activity_id: str

    policy_verdicts: SequenceNotStr[str]

    protocols: SequenceNotStr[str]

    search: str

    service_ports: Iterable[int]

    since: str

    sources: SequenceNotStr[str]

    to: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]

    visibility: SequenceNotStr[str]
