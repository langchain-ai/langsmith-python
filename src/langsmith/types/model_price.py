# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["ModelPrice"]


class ModelPrice(BaseModel):
    """A model price entry used to compute the cost of LLM runs."""

    completion_cost: str
    """Cost in US dollars per output (completion) token."""

    match_pattern: str
    """
    Regular expression matched against the run's model name, for example
    `^gpt-4o-mini$`.
    """

    name: str
    """Display name for the entry, usually the model name."""

    prompt_cost: str
    """Cost in US dollars per input (prompt) token."""

    id: Optional[str] = None
    """ID of the entry."""

    completion_cost_details: Optional[Dict[str, str]] = None
    """
    Cost in US dollars per output token for specific token types, keyed by the token
    detail name the run reports, for example `audio`. Output tokens not covered here
    are priced at `completion_cost`.
    """

    match_path: Optional[List[str]] = None
    """
    Invocation parameter keys checked, in order, for the model name when the run
    does not report `ls_model_name` metadata.
    """

    api_model_config_id: Optional[str] = FieldInfo(alias="model_config_id", default=None)
    """Saved model configuration this price belongs to.

    It prices only runs made through that configuration, such as LLM gateway
    requests, and takes precedence over prices matched by model name. Set exactly
    one of this and `match_pattern`; a request with both or neither is rejected
    with 422.
    """

    organization_id: Optional[str] = None
    """
    Organization that owns the entry, which every workspace in it prices against
    unless the workspace overrides it. Null otherwise.
    """

    prompt_cost_details: Optional[Dict[str, str]] = None
    """
    Cost in US dollars per input token for specific token types, keyed by the token
    detail name the run reports, for example `cache_read`. Input tokens not covered
    here are priced at `prompt_cost`.
    """

    prompt_tokens_above: Optional[int] = None
    """
    Only price requests with more input tokens than this, for long-context pricing
    tiers. Null applies to every request.
    """

    provider: Optional[str] = None
    """
    Only price runs from this provider (the `ls_provider` metadata,
    case-insensitive), for example `openai` or `anthropic`. Null matches any
    provider.
    """

    scope: Optional[Literal["BUILTIN", "ORGANIZATION", "WORKSPACE"]] = None
    """Which scope owns the entry. Server-assigned from the route that created it."""

    start_time: Optional[datetime] = None
    """Only price runs that started at or after this time.

    Null applies to runs from any time.
    """

    tenant_id: Optional[str] = None
    """Workspace that owns the entry.

    Null for organization entries and for LangSmith default entries.
    """
