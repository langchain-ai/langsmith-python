# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["ItemRetrievePlacementResponse"]


class ItemRetrievePlacementResponse(BaseModel):
    cursor: Optional[str] = None

    item_type: Optional[Literal["RUN", "THREAD"]] = None

    position: Optional[int] = None

    section: Optional[Literal["needs_my_review", "needs_others_review", "waiting_on_others", "archived"]] = None

    waiting_on_others_cursor: Optional[str] = None
    """
    For an item in needs_others_review, the cursor that opens it in
    waiting_on_others instead, for clients that show that list in its place. Null
    opens the first page; null for every other section.
    """
