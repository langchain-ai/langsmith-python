# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional
from datetime import datetime
from typing_extensions import Literal, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["SessionUpdateV2Params"]


class SessionUpdateV2Params(TypedDict, total=False):
    default_dataset_id: Optional[str]
    """The project's default dataset, used when adding its runs to a dataset.

    Null clears it.
    """

    description: Optional[str]
    """Project description. Null clears it."""

    end_time: Annotated[Union[str, datetime, None], PropertyInfo(format="iso8601")]
    """When the project ended, as an ISO 8601 timestamp. Null clears it."""

    extra: Optional[object]
    """Project metadata.

    Its top-level keys are merged into the existing value; a key set to null is
    removed. Null clears all of it.
    """

    longlived_ttl_days: Optional[int]
    """Retention in days for traces while trace_tier is LONG_LIVED.

    One of the deployment's allowed values (allowed_longlived_ttl_days in /info).
    The value is kept while trace_tier is SHORT_LIVED. Null means the project uses
    the workspace retention.
    """

    name: str
    """New project name. Cannot be null."""

    trace_tier: Literal["LONG_LIVED", "SHORT_LIVED"]
    """Retention tier for new traces: LONG_LIVED or SHORT_LIVED.

    Changing it requires the permission to increase or decrease the project's trace
    tier.
    """
