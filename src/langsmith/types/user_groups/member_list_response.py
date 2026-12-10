# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["MemberListResponse"]


class MemberListResponse(BaseModel):
    created_at: str

    identity_id: str
