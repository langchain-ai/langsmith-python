# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["MemberAddResponse", "Status"]


class Status(BaseModel):
    id: str

    status: Literal["CREATED", "UNCHANGED", "FAILED"]

    description: Optional[str] = None


class MemberAddResponse(BaseModel):
    statuses: List[Status]
