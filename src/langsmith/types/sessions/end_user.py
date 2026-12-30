# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from datetime import datetime

from ..._models import BaseModel

__all__ = ["EndUser"]


class EndUser(BaseModel):
    created_at: datetime

    traits: object

    updated_at: datetime

    user_id: str
