# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, TypedDict

from ..._types import SequenceNotStr

__all__ = ["ThreadRetrieveParams"]


class ThreadRetrieveParams(TypedDict, total=False):
    include: List[Literal["agent"]]
    """Relations to include. `agent` adds the current agent id and name."""

    select: SequenceNotStr[str]
    """State keys to keep in `values`, each as `values.<key>`, such as `values.files`.

    Other fields are always returned, and keys the state lacks are left out. Omit to
    return the whole state.
    """
