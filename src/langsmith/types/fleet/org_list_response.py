# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["OrgListResponse"]


class OrgListResponse(BaseModel):
    id: Optional[str] = None

    display_name: Optional[str] = None

    is_personal: Optional[bool] = None
