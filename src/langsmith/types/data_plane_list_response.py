# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from .._models import BaseModel
from .data_plane import DataPlane

__all__ = ["DataPlaneListResponse"]


class DataPlaneListResponse(BaseModel):
    data_planes: Optional[List[DataPlane]] = None
