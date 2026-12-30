# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ...._models import BaseModel

__all__ = ["TenantListResponse"]


class TenantListResponse(BaseModel):
    id: Optional[str] = None

    created_at: Optional[str] = None

    data_plane_name: Optional[str] = None

    data_plane_region: Optional[str] = None

    data_plane_url: Optional[str] = None

    is_personal: Optional[bool] = None

    name: Optional[str] = None

    organization_id: Optional[str] = None

    permissions: Optional[List[str]] = None

    tenant_handle: Optional[str] = None
