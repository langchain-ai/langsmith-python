# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["ReviewerCreateResponse"]


class ReviewerCreateResponse(BaseModel):
    identity_id: Optional[str] = None
    """Identity ID of the reviewer that was added."""
