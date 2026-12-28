"""Shared token-usage mapping.

``_create_usage_metadata`` normalizes an OpenAI-shaped token ``usage`` dict into
LangSmith's canonical :class:`~langsmith.schemas.UsageMetadata`. It lives here —
not in ``langsmith.wrappers._openai`` — so integrations can reuse it without
importing the ``wrappers`` package. ``wrappers._openai`` re-exports it for
backwards compatibility.
"""

from __future__ import annotations

from typing import Optional

from langsmith.schemas import InputTokenDetails, OutputTokenDetails, UsageMetadata


# OpenAI reports Priority processing as "fast" on newer models; price maps
# store that tier under priority_* keys.
_SERVICE_TIER_KEYS = {
    "priority": "priority",
    "fast": "priority",
    "flex": "flex",
    "ultrafast": "ultrafast",
}


def _create_usage_metadata(oai_token_usage: dict, service_tier: Optional[str] = None) -> UsageMetadata:
    recognized_service_tier = _SERVICE_TIER_KEYS.get(service_tier) if service_tier else None
    service_tier_prefix = f"{recognized_service_tier}_" if recognized_service_tier else ""

    input_tokens = oai_token_usage.get("prompt_tokens") or oai_token_usage.get("input_tokens") or 0
    output_tokens = oai_token_usage.get("completion_tokens") or oai_token_usage.get("output_tokens") or 0
    total_tokens = oai_token_usage.get("total_tokens") or input_tokens + output_tokens
    raw_input_details = (
        oai_token_usage.get("prompt_tokens_details") or oai_token_usage.get("input_tokens_details") or {}
    )
    # Price maps store standard cache writes as "cache_creation" and tiered
    # ones as "<tier>_cache_write".
    cache_write_key = f"{service_tier_prefix}cache_write" if recognized_service_tier else "cache_creation"
    input_token_details: dict = {
        "audio": raw_input_details.get("audio_tokens"),
        f"{service_tier_prefix}cache_read": raw_input_details.get("cached_tokens"),
        # Zero writes are dropped so runs without them keep their old shape.
        cache_write_key: raw_input_details.get("cache_write_tokens") or None,
    }
    output_token_details: dict = {
        "audio": (
            oai_token_usage.get("completion_tokens_details") or oai_token_usage.get("output_tokens_details") or {}
        ).get("audio_tokens"),
        f"{service_tier_prefix}reasoning": (
            oai_token_usage.get("completion_tokens_details") or oai_token_usage.get("output_tokens_details") or {}
        ).get("reasoning_tokens"),
    }

    if recognized_service_tier:
        # Avoid counting cache read/write and reasoning tokens towards the
        # service tier token count since service tier tokens are already
        # priced differently
        input_token_details[recognized_service_tier] = (
            input_tokens
            - (input_token_details.get(f"{service_tier_prefix}cache_read") or 0)
            - (input_token_details.get(cache_write_key) or 0)
        )
        output_token_details[recognized_service_tier] = output_tokens - (
            output_token_details.get(f"{service_tier_prefix}reasoning") or 0
        )

    return UsageMetadata(
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        total_tokens=total_tokens,
        input_token_details=InputTokenDetails(**{k: v for k, v in input_token_details.items() if v is not None}),
        output_token_details=OutputTokenDetails(**{k: v for k, v in output_token_details.items() if v is not None}),
    )
