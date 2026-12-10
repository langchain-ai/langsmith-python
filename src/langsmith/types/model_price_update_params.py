# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from datetime import datetime
from typing_extensions import Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["ModelPriceUpdateParams"]


class ModelPriceUpdateParams(TypedDict, total=False):
    completion_cost: Required[Union[float, str]]
    """Cost in US dollars per output (completion) token."""

    name: Required[str]
    """Display name for the entry, usually the model name."""

    prompt_cost: Required[Union[float, str]]
    """Cost in US dollars per input (prompt) token."""

    completion_cost_details: Optional[Dict[str, Union[float, str]]]
    """
    Cost in US dollars per output token for specific token types, keyed by the token
    detail name the run reports, for example `audio`. Output tokens not covered here
    are priced at `completion_cost`.
    """

    match_path: SequenceNotStr[str]
    """
    Invocation parameter keys checked, in order, for the model name when the run
    does not report `ls_model_name` metadata.
    """

    match_pattern: str
    """
    Regular expression matched against the run's model name, for example
    `^gpt-4o-mini$`.
    """

    model_config_id: Optional[str]
    """Saved model configuration this price belongs to.

    It prices only runs made through that configuration, such as LLM gateway
    requests, and takes precedence over prices matched by model name. Set exactly
    one of this and `match_pattern`; a request with both or neither is rejected
    with 422.
    """

    prompt_cost_details: Optional[Dict[str, Union[float, str]]]
    """
    Cost in US dollars per input token for specific token types, keyed by the token
    detail name the run reports, for example `cache_read`. Input tokens not covered
    here are priced at `prompt_cost`.
    """

    prompt_tokens_above: Optional[int]
    """
    Only price requests with more input tokens than this, for long-context pricing
    tiers. Null applies to every request.
    """

    provider: Optional[str]
    """
    Only price runs from this provider (the `ls_provider` metadata,
    case-insensitive), for example `openai` or `anthropic`. Null matches any
    provider.
    """

    start_time: Annotated[Union[str, datetime, None], PropertyInfo(format="iso8601")]
    """Only price runs that started at or after this time.

    Null applies to runs from any time.
    """
