# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from ..._models import BaseModel

__all__ = ["NetworkActivity", "Decision"]


class Decision(BaseModel):
    layer: Optional[str] = None

    reason: Optional[str] = None

    revision: Optional[str] = None

    verdict: Optional[str] = None


class NetworkActivity(BaseModel):
    activity_id: Optional[str] = None

    activity_version: Optional[int] = None

    aggregation_count: Optional[int] = None

    aggregation_unit: Optional[str] = None

    auth_verdict: Optional[str] = None

    byte_scope: Optional[str] = None

    bytes_received: Optional[int] = None

    bytes_sent: Optional[int] = None

    decisions: Optional[List[Decision]] = None

    destination_host: Optional[str] = None

    destination_ip: Optional[str] = None

    destination_port: Optional[int] = None

    direction: Optional[str] = None

    dns_query_type: Optional[int] = None

    dns_response_code: Optional[int] = None

    ended_at: Optional[datetime] = None

    event_id: Optional[str] = None

    failure_reason: Optional[str] = None

    guest_reported: Optional[bool] = None

    http_status: Optional[int] = None

    method: Optional[str] = None

    observed_at: Optional[datetime] = None

    outcome: Optional[str] = None

    parent_activity_id: Optional[str] = None

    policy_verdict: Optional[str] = None

    producer_id: Optional[str] = None

    producer_sequence: Optional[int] = None

    protocol: Optional[str] = None

    response_origin: Optional[str] = None

    service_port: Optional[int] = None

    source: Optional[str] = None

    sources: Optional[List[str]] = None

    started_at: Optional[datetime] = None

    visibility: Optional[str] = None
