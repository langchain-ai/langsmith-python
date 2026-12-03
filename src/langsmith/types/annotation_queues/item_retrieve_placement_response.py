# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["ItemRetrievePlacementResponse"]


class ItemRetrievePlacementResponse(BaseModel):
    agreement_cursor: Optional[str] = None
    """
    Cursor for the items list with status=archived and, when has_unresolved_keys is
    true, agreement=disagreed&has_unresolved_keys=true, otherwise
    has_unresolved_keys=false. Null opens the first page.
    """

    cursor: Optional[str] = None

    has_unresolved_keys: Optional[bool] = None
    """
    Whether an archived item has a disagreed rubric key with no final answer.
    Omitted unless the item is archived and multi-reviewer queues are on.
    """

    item_type: Optional[Literal["RUN", "THREAD"]] = None

    position: Optional[int] = None

    section: Optional[Literal["needs_my_review", "needs_others_review", "waiting_on_others", "archived"]] = None

    waiting_on_others_cursor: Optional[str] = None
    """
    For an item in needs_others_review, the cursor that opens it in
    waiting_on_others instead, for clients that show that list in its place. Null
    opens the first page; null for every other section.
    """
