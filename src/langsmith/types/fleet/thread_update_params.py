# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime
from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["ThreadUpdateParams", "Metadata"]


class ThreadUpdateParams(TypedDict, total=False):
    metadata: Metadata

    title: str
    """New thread title. Send null to clear it."""


class Metadata(TypedDict, total=False):
    is_pinned: bool
    """Whether the thread is pinned."""

    is_test_run: bool
    """Whether the thread is a test run."""

    read_status: bool
    """Whether the thread has been read."""

    sandbox_recreated_at: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """When the thread's sandbox was last recreated."""
