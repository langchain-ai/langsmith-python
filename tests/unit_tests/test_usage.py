"""Service-tier token keys from the shared OpenAI usage mapping.

`_create_usage_metadata` backs both `wrap_openai` and the OpenAI Agents SDK
processor, so the tier mapping is tested here directly rather than only
through the processor.
"""

import pytest

from langsmith._internal._usage import _create_usage_metadata

RESPONSES_USAGE = {
    "input_tokens": 100,
    "input_tokens_details": {"cached_tokens": 40},
    "output_tokens": 20,
    "output_tokens_details": {"reasoning_tokens": 5},
    "total_tokens": 120,
}

CHAT_COMPLETIONS_USAGE = {
    "prompt_tokens": 100,
    "prompt_tokens_details": {"cached_tokens": 40},
    "completion_tokens": 20,
    "completion_tokens_details": {"reasoning_tokens": 5},
    "total_tokens": 120,
}


@pytest.mark.parametrize("usage", [RESPONSES_USAGE, CHAT_COMPLETIONS_USAGE], ids=["responses", "chat"])
@pytest.mark.parametrize(
    ("service_tier", "prefix"),
    [
        ("priority", "priority"),
        # OpenAI reports Priority as "fast" on newer models; price maps store it under priority_*.
        ("fast", "priority"),
        ("flex", "flex"),
        ("ultrafast", "ultrafast"),
    ],
)
def test_recognized_tier_prefixes_token_details(usage, service_tier, prefix):
    result = _create_usage_metadata(usage, service_tier)

    assert result["input_tokens"] == 100
    assert result["output_tokens"] == 20
    assert result["total_tokens"] == 120
    # Cache reads and reasoning are carved out of the tier's plain token count
    # so they aren't priced twice.
    assert result["input_token_details"] == {prefix: 60, f"{prefix}_cache_read": 40}
    assert result["output_token_details"] == {prefix: 15, f"{prefix}_reasoning": 5}


@pytest.mark.parametrize("service_tier", [None, "", "default", "auto", "scale", "unknown"])
def test_standard_or_unknown_tier_uses_unprefixed_keys(service_tier):
    result = _create_usage_metadata(RESPONSES_USAGE, service_tier)

    assert result["input_token_details"] == {"cache_read": 40}
    assert result["output_token_details"] == {"reasoning": 5}


def test_tier_without_cache_or_reasoning_counts_all_tokens():
    usage = {"input_tokens": 100, "output_tokens": 20, "total_tokens": 120}

    result = _create_usage_metadata(usage, "fast")

    assert result["input_token_details"] == {"priority": 100}
    assert result["output_token_details"] == {"priority": 20}


@pytest.mark.parametrize("details_key", ["input_tokens_details", "prompt_tokens_details"])
@pytest.mark.parametrize("service_tier", [None, "default"])
def test_cache_writes_on_standard_tier_are_cache_creation(details_key, service_tier):
    usage = {
        "input_tokens" if details_key == "input_tokens_details" else "prompt_tokens": 100,
        details_key: {"cached_tokens": 40, "cache_write_tokens": 30},
        "output_tokens": 20,
        "total_tokens": 120,
    }

    result = _create_usage_metadata(usage, service_tier)

    assert result["input_token_details"] == {"cache_read": 40, "cache_creation": 30}


@pytest.mark.parametrize(
    ("service_tier", "prefix"),
    [("priority", "priority"), ("fast", "priority"), ("flex", "flex"), ("ultrafast", "ultrafast")],
)
def test_cache_writes_on_tier_use_tier_cache_write_key(service_tier, prefix):
    usage = {
        "input_tokens": 100,
        "input_tokens_details": {
            "cached_tokens": 40,
            "cache_write_tokens": 30,
            "cache_write_tokens_details": {"ttl_30m_tokens": 10, "ttl_12h_tokens": 20},
        },
        "output_tokens": 20,
        "total_tokens": 120,
    }

    result = _create_usage_metadata(usage, service_tier)

    # Cache writes come out of the tier's plain input count, like cache reads.
    assert result["input_token_details"] == {
        prefix: 30,
        f"{prefix}_cache_read": 40,
        f"{prefix}_cache_write": 30,
    }


def test_zero_cache_writes_are_omitted():
    usage = {
        "input_tokens": 100,
        "input_tokens_details": {"cached_tokens": 40, "cache_write_tokens": 0},
        "output_tokens": 20,
        "total_tokens": 120,
    }

    assert _create_usage_metadata(usage)["input_token_details"] == {"cache_read": 40}
    assert _create_usage_metadata(usage, "priority")["input_token_details"] == {
        "priority": 60,
        "priority_cache_read": 40,
    }
