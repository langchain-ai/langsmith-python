# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["SessionDeleteManyResponse", "Status"]


class Status(BaseModel):
    id: str
    """Project ID, as requested."""

    status: Literal["DELETED", "FAILED"]
    """
    DELETED when the project is gone, including when it was already absent. FAILED
    when it was kept; description says why.
    """

    description: Optional[str] = None
    """Why the project was kept. Present only when status is FAILED."""


class SessionDeleteManyResponse(BaseModel):
    statuses: List[Status]
