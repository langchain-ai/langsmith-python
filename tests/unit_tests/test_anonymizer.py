# mypy: disable-error-code="annotation-unchecked"
import copy
import json
import random
import re
import timeit
import uuid
from collections import OrderedDict, defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from typing import Any, Callable, List, Optional, Union, cast
from unittest.mock import MagicMock
from uuid import uuid4

import pytest
from pydantic import BaseModel

import langsmith.anonymizer as anonymizer_module
from langsmith import Client, traceable, tracing_context
from langsmith.anonymizer import (
    DEFAULT_SECRET_RULES,
    SECRET_PLACEHOLDER,
    RuleNodeProcessor,
    StringNodeRule,
    _extract_string_nodes,
    create_anonymizer,
    create_secret_anonymizer,
)
from langsmith.secret import LangSmithSecret

EMAIL_REGEX = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")
UUID_REGEX = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")


def test_replacer_function():
    def replacer(text: str, _: List[Union[str, int]]):
        text = EMAIL_REGEX.sub("[email address]", text)
        text = UUID_REGEX.sub("[uuid]", text)
        return text

    assert create_anonymizer(replacer)(
        {
            "message": "Hello, this is my email: hello@example.com",
            "metadata": str(uuid4()),
        }
    ) == {
        "message": "Hello, this is my email: [email address]",
        "metadata": "[uuid]",
    }

    assert create_anonymizer(replacer)(["human", "hello@example.com"]) == [
        "human",
        "[email address]",
    ]
    assert create_anonymizer(replacer)("hello@example.com") == "[email address]"


def test_replacer_lambda():
    assert create_anonymizer(lambda text: EMAIL_REGEX.sub("[email address]", text))(
        {
            "message": "Hello, this is my email: hello@example.com",
        }
    ) == {
        "message": "Hello, this is my email: [email address]",
    }


def test_replacer_declared():
    replacers = [
        StringNodeRule(pattern=EMAIL_REGEX, replace="[email address]"),
        StringNodeRule(pattern=UUID_REGEX, replace="[uuid]"),
    ]

    assert create_anonymizer(replacers)(
        {
            "message": "Hello, this is my email: hello@example.com",
            "metadata": str(uuid4()),
        }
    ) == {
        "message": "Hello, this is my email: [email address]",
        "metadata": "[uuid]",
    }

    assert create_anonymizer(replacers)(["human", "hello@example.com"]) == [
        "human",
        "[email address]",
    ]

    assert create_anonymizer(replacers)("hello@example.com") == "[email address]"


def test_replacer_declared_in_traceable():
    replacers = [
        StringNodeRule(pattern=EMAIL_REGEX, replace="[email address]"),
        StringNodeRule(pattern=UUID_REGEX, replace="[uuid]"),
    ]
    anonymizer = create_anonymizer(replacers)
    mock_client = Client(
        session=MagicMock(),
        auto_batch_tracing=False,
        anonymizer=anonymizer,
        api_url="http://localhost:1984",
        api_key="123",
    )

    user_email = "my-test@langchain.ai"
    user_id = "4ae21a90-d43b-4017-bb21-4fd9add235ff"

    class MyOutput(BaseModel):
        user_email: str
        user_id: uuid.UUID
        body: str

    class MyInput(BaseModel):
        from_email: str

    @traceable(client=mock_client)
    def my_func(body: str, from_: MyInput) -> MyOutput:
        return MyOutput(user_email=user_email, user_id=user_id, body=body)

    body_ = "Hello from Pluto"
    with tracing_context(enabled=True):
        res = my_func(body_, from_=MyInput(from_email="my-from-test@langchain.ai"))
    expected = MyOutput(user_email=user_email, user_id=uuid.UUID(user_id), body=body_)
    assert res == expected
    # get posts
    posts = [
        json.loads(call[2]["data"])
        for call in mock_client.session.request.mock_calls
        if call.args and call.args[1].endswith("runs")
    ]

    patches = [
        json.loads(call[2]["data"])
        for call in mock_client.session.request.mock_calls
        if call.args and cast(str, call.args[0]).lower() == "patch" and "/runs" in call.args[1]
    ]

    expected_inputs = {"from_": {"from_email": "[email address]"}, "body": body_}
    expected_outputs = {
        "user_email": "[email address]",
        "user_id": "[uuid]",
        "body": body_,
    }

    assert len(posts) == 1
    posted_data = posts[0]
    assert posted_data["inputs"] == expected_inputs
    assert len(patches) == 1
    patched_data = patches[0]
    if "inputs" in patched_data:
        assert patched_data["inputs"] == expected_inputs
    assert patched_data["outputs"] == expected_outputs


def test_rule_node_processor_scrub_sensitive_info():
    rules = [
        StringNodeRule(pattern=re.compile(r"\b\d{3}-\d{2}-\d{4}\b"), replace="[ssn]"),
        StringNodeRule(
            pattern=re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"),
            replace="[email]",
        ),
        StringNodeRule(pattern=re.compile(r"\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b"), replace="[phone]"),
    ]
    processor = RuleNodeProcessor(rules)

    nodes = [
        {"value": "My SSN is 123-45-6789.", "path": ["field1"]},
        {"value": "Contact me at john.doe@example.com.", "path": ["field2"]},
        {"value": "Call me on 123-456-7890.", "path": ["field3"]},
    ]

    expected = [
        {"value": "My SSN is [ssn].", "path": ["field1"]},
        {"value": "Contact me at [email].", "path": ["field2"]},
        {"value": "Call me on [phone].", "path": ["field3"]},
    ]

    result = processor.mask_nodes(nodes)

    assert result == expected


def test_rule_node_processor_default_replace():
    rules = [
        StringNodeRule(pattern=re.compile(r"sensitive")),
    ]
    processor = RuleNodeProcessor(rules)

    nodes = [
        {"value": "This contains sensitive data", "path": ["field1"]},
    ]

    expected = [
        {"value": "This contains [redacted] data", "path": ["field1"]},
    ]

    result = processor.mask_nodes(nodes)
    assert result == expected


# ── create_secret_anonymizer (curated preset) ────────────────────────────────

# Fixtures are assembled at runtime so no literal secret-shaped string sits in
# source (the repo secret-scanner would otherwise rewrite them).
SECRET_SAMPLES = {
    "anthropic": "sk-ant-api03-" + "A" * 30,
    "openai_project": "sk-proj-" + "a" * 30,
    "openai_legacy": "sk-" + "a" * 48,
    "langsmith_lsv2": "lsv2_pt_" + "a" * 36 + "_" + "b" * 10,
    "langsmith_legacy": "ls__" + "a" * 24,
    "github_pat": "ghp_" + "A" * 36,
    "github_fine_grained": "github_pat_" + "A" * 82,
    "gitlab": "glpat-" + "a" * 20,
    "aws": "AKIA" + "IOSFODNN7EXAMPLE",
    "aws_a3t": "A3TX" + "A" * 16,
    "google_api": "AIza" + "A" * 35,
    "google_oauth": "ya29.A0ARrdaM-abcdef1234567890",
    "slack_token": "-".join(["xoxb", "ABCDEFGHIJ0123456789xy"]),
    "slack_app": "xapp-1-" + "A" * 16,
    "slack_webhook": "https://hooks.slack.com/services/T00000000/B00000000/abcdef1234",
    "stripe": "sk_live_" + "a" * 24,
    "npm": "npm_" + "a" * 36,
    "pypi": "pypi-AgEIcHlwaS" + "A" * 50,
    "sendgrid": "SG." + "a" * 22 + "." + "b" * 43,
    "jwt": "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NSJ9.SflKxwRJSMeKKF2QT4fwpMeJf36",
}


@pytest.mark.parametrize("secret", SECRET_SAMPLES.values(), ids=SECRET_SAMPLES.keys())
def test_secret_anonymizer_redacts(secret):
    redact = create_secret_anonymizer()
    out = redact(f"value is {secret} end")
    assert secret not in out
    assert SECRET_PLACEHOLDER in out


def test_secret_anonymizer_redacts_pem_block():
    redact = create_secret_anonymizer()
    begin = " ".join(["-----BEGIN", "RSA", "PRIVATE", "KEY-----"])
    end = " ".join(["-----END", "RSA", "PRIVATE", "KEY-----"])
    pem = "\n".join([begin, "a" * 64, end])
    assert redact({"file": pem}) == {"file": SECRET_PLACEHOLDER}


def test_secret_anonymizer_redacts_multi_segment_langsmith_key():
    redact = create_secret_anonymizer()
    key = "lsv2_pt_" + "a" * 36 + "_" + "b" * 10
    # Bare context (no assignment); exact equality catches a leaked tail.
    assert redact(f"using {key} now") == f"using {SECRET_PLACEHOLDER} now"


def test_secret_anonymizer_redacts_pgp_block():
    redact = create_secret_anonymizer()
    begin = " ".join(["-----BEGIN", "PGP", "PRIVATE", "KEY", "BLOCK-----"])
    end = " ".join(["-----END", "PGP", "PRIVATE", "KEY", "BLOCK-----"])
    block = "\n".join([begin, "a" * 64, end])
    assert redact({"file": block}) == {"file": SECRET_PLACEHOLDER}


def test_secret_anonymizer_preserves_bearer_scheme():
    # Parity with the JS preset: keep the "Bearer " scheme, redact the token.
    redact = create_secret_anonymizer()
    assert redact("Authorization: Bearer aB3xY7zQ1234567890") == f"Authorization: Bearer {SECRET_PLACEHOLDER}"


def test_secret_anonymizer_structural_rules():
    redact = create_secret_anonymizer()
    assert redact("MY_SERVICE_TOKEN=abcdef1234567890") == f"MY_SERVICE_TOKEN={SECRET_PLACEHOLDER}"
    assert redact('{"api_key": "abcdef1234567890"}') == f'{{"api_key": "{SECRET_PLACEHOLDER}"}}'
    assert redact("header: Bearer aB3xY7zQ1234567890") == f"header: Bearer {SECRET_PLACEHOLDER}"
    assert (
        redact("postgres://user:sup3rs3cretpw@db.example.com:5432/app")
        == f"postgres://user:{SECRET_PLACEHOLDER}@db.example.com:5432/app"
    )


@pytest.mark.parametrize(
    "name",
    ["langsmithLicenseKey", "langsmith_license_key", "apiKeySalt", "api_key_salt"],
)
def test_secret_anonymizer_redacts_license_keys_and_api_key_salts(name):
    value = "fake_" + "A1b2C3d4" * 5
    redact = create_secret_anonymizer()
    assert redact({"tool_output": f"{name}: {value}"}) == {"tool_output": f"{name}: {SECRET_PLACEHOLDER}"}


@pytest.mark.parametrize(
    "value",
    [
        "123e4567-e89b-12d3-a456-426614174000",  # UUID
        "e83c5163316f89bfbde7d9ab23ca2e25604af290",  # 40-char git SHA
        "total = compute_sum(items) + 42",  # ordinary code
        "The deployment finished successfully in 12 seconds.",  # prose
        "count=5",  # short, non-sensitive assignment
        'description="a reasonably long human description"',  # non-sensitive name
        'tokenizer: "cl100k_base"',  # "token" must not match mid-word
        "tokens_used: 123456",  # keyword as a prefix of a longer word
        "apiKeySaltLength: reasonablevalue",  # keep non-secret key suffixes
    ],
)
def test_secret_anonymizer_precision_guards(value):
    redact = create_secret_anonymizer()
    assert redact(value) == value


def test_secret_anonymizer_redacts_credential_after_scheme_word():
    # The structural api-key rule must not stop at "Bearer" and leave the token.
    redact = create_secret_anonymizer()
    out = redact("X-Api-Key: Bearer tok_abcdefghij")
    assert "tok_abcdefghij" not in out
    assert out == f"X-Api-Key: {SECRET_PLACEHOLDER}"


def test_secret_anonymizer_stops_at_query_separators():
    redact = create_secret_anonymizer()
    assert redact("/api?api_key=ABCDEF123456&user=bob") == f"/api?api_key={SECRET_PLACEHOLDER}&user=bob"


def test_secret_anonymizer_redacts_empty_username_connection_string():
    redact = create_secret_anonymizer()
    assert redact("redis://:sup3rs3cretpw@host:6379") == f"redis://:{SECRET_PLACEHOLDER}@host:6379"


def test_secret_anonymizer_redacts_lowercase_bare_bearer():
    redact = create_secret_anonymizer()
    assert redact("sent bearer aB3xY7zQ1234567890 here") == f"sent bearer {SECRET_PLACEHOLDER} here"


def test_secret_anonymizer_nested_payload():
    redact = create_secret_anonymizer()
    payload = {
        "messages": [
            {
                "role": "assistant",
                "content": [
                    {
                        "type": "tool_call",
                        "args": {"command": "export OPENAI_API_KEY=sk-" + "a" * 48},
                    }
                ],
            }
        ]
    }
    out = redact(payload)
    command = out["messages"][0]["content"][0]["args"]["command"]
    assert SECRET_PLACEHOLDER in command
    assert "aaaa" not in command


def test_secret_anonymizer_extra_rules():
    redact = create_secret_anonymizer(
        extra_rules=[StringNodeRule(pattern=re.compile(r"INTERNAL-[0-9]{6}"), replace=SECRET_PLACEHOLDER)]
    )
    assert redact("ticket INTERNAL-123456") == f"ticket {SECRET_PLACEHOLDER}"
    # Defaults still active.
    assert SECRET_PLACEHOLDER in redact("key sk-ant-" + "a" * 24)


def test_default_secret_rules_all_set_explicit_token():
    for rule in DEFAULT_SECRET_RULES:
        assert SECRET_PLACEHOLDER in (rule.get("replace") or "")


def test_secret_anonymizer_in_traceable():
    anonymizer = create_secret_anonymizer()
    mock_client = Client(
        session=MagicMock(),
        auto_batch_tracing=False,
        anonymizer=anonymizer,
        api_url="http://localhost:1984",
        api_key="123",
    )

    aws_key = "AKIA" + "IOSFODNN7EXAMPLE"
    anthropic_key = "sk-ant-api03-" + "A" * 30

    @traceable(client=mock_client)
    def my_func(api_key: str) -> dict:
        return {"note": f"leaked {anthropic_key} here"}

    with tracing_context(enabled=True):
        my_func(aws_key)

    posts = [
        json.loads(call[2]["data"])
        for call in mock_client.session.request.mock_calls
        if call.args and call.args[1].endswith("runs")
    ]
    assert len(posts) == 1
    blob = json.dumps(posts[0])
    assert aws_key not in blob
    assert anthropic_key not in blob
    assert SECRET_PLACEHOLDER in blob


def _fastest_walk_seconds(n: int) -> float:
    """Fastest of 3 runs: noise only ever adds time, so the min is the real cost."""
    payload = {"records": [{"id": f"r{i}", "text": "x" * 32} for i in range(n)]}
    walk = partial(_extract_string_nodes, payload, {"max_depth": 10})
    return min(timeit.repeat(walk, repeat=3, number=1))


def test_extract_string_nodes_scales_linearly():
    """8x the nodes must cost ~8x the time, not ~64x: `list.pop(0)` was O(n)."""
    assert _fastest_walk_seconds(16_000) / _fastest_walk_seconds(2_000) < 30


def test_extract_string_nodes_order_and_max_depth():
    """Locks the traversal contract the scaling fix must not change."""
    data = {"a": "1", "b": ["2", {"c": "3"}], "n": 7, "ok": True}

    assert _extract_string_nodes(data, {"max_depth": 10}) == [
        {"value": "1", "path": ["a"]},
        {"value": "2", "path": ["b", 0]},
        {"value": "3", "path": ["b", 1, "c"]},
    ]
    # Depth 2 reaches b[0] but not b[1]["c"]; non-strings are never emitted.
    assert _extract_string_nodes(data, {"max_depth": 2}) == [
        {"value": "1", "path": ["a"]},
        {"value": "2", "path": ["b", 0]},
    ]


# ── create_secret_anonymizer(cache=True) ─────────────────────────────────────
# The cached anonymizer walks payloads itself and reuses earlier results. It
# must redact exactly as the uncached one does, so these tests compare the two
# on the same payloads.

_SECRET = "sk-ant-" + "A" * 40
_ASSIGNMENT = f"export API_KEY={_SECRET}"

_TWICE_MASKED = "token=a://:&@"
"""Masks to one string, and that string masks to another."""

_PAST_LIMIT = 30
"""Nesting levels to build; more than the secret anonymizer enters."""


class _Items(list):
    """A `list` subclass."""


class _Text(str):
    """A `str` subclass that is not a `LangSmithSecret`."""


class _AnyCase(str):
    """A `str` subclass that equals, and hashes like, any other casing of itself."""

    def __eq__(self, other: object) -> bool:
        return isinstance(other, str) and str(self).lower() == str(other).lower()

    def __hash__(self) -> int:
        return hash(str(self).lower())


def _history(turn: int) -> dict:
    """Build a traced-run payload whose history grows by one turn per call."""
    messages: list = [{"role": "system", "content": "You are helpful."}]
    for i in range(turn):
        command = f"curl -H 'Authorization: Bearer {_SECRET}'"
        messages.extend(
            [
                {"role": "user", "content": f"step {i}: export API_KEY={_SECRET}"},
                {
                    "role": "assistant",
                    "content": [{"type": "text", "text": "Done."}],
                    "tool_calls": [{"args": {"cmd": command}}],
                },
                {"role": "tool", "content": "plain output " * 20},
            ]
        )
    return {"messages": messages, "nested": {"a": [{"b": [[f"token={_SECRET}"]]}]}}


def _typed(value: object) -> object:
    """Describe `value` with exact types, so a masked secret is not a `str`."""
    if isinstance(value, dict):
        return type(value), [(key, _typed(item)) for key, item in value.items()]
    if isinstance(value, (list, tuple)):
        return type(value), [_typed(item) for item in value]
    return type(value), value


def _assert_same(build: Callable[[], Any], anonymize: Callable[[Any], Any], reference: Callable[[Any], Any]) -> Any:
    """Check that both anonymizers return and mutate a fresh payload alike."""
    expected_input, actual_input = build(), build()
    expected, actual = reference(expected_input), anonymize(actual_input)
    assert _typed(actual) == _typed(expected)
    assert _typed(actual_input) == _typed(expected_input)
    assert (actual is actual_input) == (expected is expected_input)
    return actual


def _nest(leaf: object, depth: int, kind: str) -> object:
    """Wrap `leaf` in `depth` containers."""
    value = leaf
    for level in range(depth):
        as_list = kind == "list" or (kind == "mixed" and level % 2 == 0)
        value = [value] if as_list else {"key": value}
    return value


def _ladder() -> dict:
    """Put secrets in dict values and list items at every nesting level."""
    node: dict = {"text": _ASSIGNMENT}
    for level in range(_PAST_LIMIT):
        items = [f"level {level} token={_SECRET}", level, None, {"text": _ASSIGNMENT}]
        node = {"text": _ASSIGNMENT, "items": items, "next": node}
    return node


def _leaves() -> dict:
    """Mix every kind of leaf and container around the same secret."""
    return {
        _ASSIGNMENT: "a key is never masked",
        7: _ASSIGNMENT,
        "tuple": (_ASSIGNMENT, [_ASSIGNMENT], {"key": _ASSIGNMENT}),
        "set": {_ASSIGNMENT},
        "frozenset": frozenset({_ASSIGNMENT}),
        "bytes": _ASSIGNMENT.encode(),
        "scalars": [None, 1, 1.5, True, _ASSIGNMENT],
        "marked": LangSmithSecret(_ASSIGNMENT),
        "marked_items": [LangSmithSecret(_ASSIGNMENT), _ASSIGNMENT],
        "empty": {"dict": {}, "list": [], "str": "", "tuple": ()},
        "ordered": OrderedDict(key=_ASSIGNMENT),
        "default": defaultdict(list, key=[_ASSIGNMENT]),
        "list_subclass": _Items([_ASSIGNMENT, {"key": _ASSIGNMENT}]),
        "str_subclass": [_Text(_ASSIGNMENT), _Text("plain")],
        "repeated": [_ASSIGNMENT, _ASSIGNMENT, "plain", "plain"],
    }


def _shared() -> dict:
    """Reach one list by three paths."""
    shared = [_TWICE_MASKED, {"key": f"Bearer {_SECRET}"}]
    return {"first": shared, "second": [shared, shared]}


def _random_leaf(rng: random.Random) -> object:
    plain = f"plain {rng.randrange(6)}"
    return rng.choice(
        (
            _ASSIGNMENT,
            f"{plain} Bearer {_SECRET}",
            _TWICE_MASKED,
            plain,
            "",
            LangSmithSecret(_ASSIGNMENT),
            _Text(_ASSIGNMENT),
            (_ASSIGNMENT, plain),
            rng.randrange(100),
            None,
            1.5,
            True,
        )
    )


def _random_tree(rng: random.Random, depth: int) -> object:
    """Nest containers at random around one branch `depth` levels deep."""
    if depth == 0:
        return _random_leaf(rng)
    children = [_random_tree(rng, depth - 1)]
    for _ in range(rng.randrange(4)):
        children.append(_random_tree(rng, rng.randrange(min(depth, 4))))
    rng.shuffle(children)
    kind = rng.choice(("dict", "dict", "list", "list", "items", "tuple"))
    if kind == "dict":
        return {f"key {index}": child for index, child in enumerate(children)}
    return {"list": list, "items": _Items, "tuple": tuple}[kind](children)


_SMALL_CACHES = [(1, 1_000_000), (1_000, 20), (2, 50), (3, 200)]
"""Entry and character bounds small enough to evict on every payload."""


@pytest.fixture(params=["default", *_SMALL_CACHES], ids=str)
def cached(request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch) -> Callable[[Any], Any]:
    """The cached secret anonymizer, at its default bounds and at ones that evict."""
    if request.param != "default":
        max_entries, max_chars = request.param
        monkeypatch.setattr(anonymizer_module, "_CACHE_MAX_ENTRIES", max_entries)
        monkeypatch.setattr(anonymizer_module, "_CACHE_MAX_CHARS", max_chars)
    return create_secret_anonymizer()


def test_cached_secret_anonymizer_matches_uncached_on_history(cached: Callable[[Any], Any]):
    """Repeated and growing histories redact exactly as they do without the cache."""
    reference = create_secret_anonymizer(cache=False)
    for turn in (1, 2, 3, 3, 5):
        actual = _assert_same(lambda turn=turn: _history(turn), cached, reference)
        assert _SECRET not in str(actual)


@pytest.mark.parametrize("kind", ["dict", "list", "mixed"])
def test_cached_secret_anonymizer_matches_uncached_depth_limit(cached: Callable[[Any], Any], kind: str):
    """A secret is masked at exactly the nesting levels the uncached walk reaches."""
    reference = create_secret_anonymizer(cache=False)
    masked = []
    for depth in range(_PAST_LIMIT):
        actual = _assert_same(lambda depth=depth: _nest(_ASSIGNMENT, depth, kind), cached, reference)
        masked.append(_SECRET not in str(actual))
    # The fixtures must straddle the limit, or the comparison proves nothing.
    assert masked[0]
    assert not masked[-1]
    assert masked == sorted(masked, reverse=True)


@pytest.mark.parametrize("max_depth", [None, 0, 1, 2, 10])
def test_cached_secret_anonymizer_matches_uncached_max_depth(max_depth):
    """`max_depth`, including its fallback to 10, means the same with the cache."""
    anonymize = create_secret_anonymizer(max_depth=max_depth, cache=True)
    reference = create_secret_anonymizer(max_depth=max_depth, cache=False)
    for depth in range(14):
        _assert_same(lambda depth=depth: _nest(_ASSIGNMENT, depth, "mixed"), anonymize, reference)


def test_cached_secret_anonymizer_applies_extra_rules():
    extra = [StringNodeRule(pattern=re.compile(r"INTERNAL-[0-9]{6}"), replace=SECRET_PLACEHOLDER)]
    redact = create_secret_anonymizer(extra_rules=extra, cache=True)
    for _ in range(2):
        assert redact({"a": "ticket INTERNAL-123456", "b": _ASSIGNMENT}) == {
            "a": f"ticket {SECRET_PLACEHOLDER}",
            "b": f"export API_KEY={SECRET_PLACEHOLDER}",
        }


@pytest.mark.parametrize(
    "build",
    [
        _ladder,
        _leaves,
        _shared,
        lambda: _nest(_leaves(), 23, "mixed"),
        lambda: _nest(_leaves(), 24, "mixed"),
        lambda: _ASSIGNMENT,
        lambda: "plain",
        lambda: "",
        lambda: LangSmithSecret(_ASSIGNMENT),
        lambda: _Text(_ASSIGNMENT),
        lambda: (_ASSIGNMENT, [_ASSIGNMENT]),
        lambda: None,
        lambda: 7,
        dict,
        list,
    ],
)
def test_cached_secret_anonymizer_matches_uncached_on_shapes(cached: Callable[[Any], Any], build: Callable[[], Any]):
    """Every container and leaf type is treated as it is without the cache."""
    reference = create_secret_anonymizer(cache=False)
    # The second round answers from the cache.
    for _ in range(2):
        _assert_same(build, cached, reference)


def test_cached_secret_anonymizer_matches_uncached_on_random_payloads(cached: Callable[[Any], Any]):
    """Seeded random nesting, deeper than the limit, redacts as it does without the cache."""
    reference = create_secret_anonymizer(cache=False)
    for seed in range(150):
        depth = seed % _PAST_LIMIT
        _assert_same(
            lambda seed=seed, depth=depth: _random_tree(random.Random(seed), depth),
            cached,
            reference,
        )


def test_cached_secret_anonymizer_keeps_marked_secret_type(cached: Callable[[Any], Any]):
    """A `LangSmithSecret` stays one, so the client still masks it on upload."""
    payload = cached({"key": LangSmithSecret(_ASSIGNMENT), "plain": _ASSIGNMENT})
    assert type(payload["key"]) is LangSmithSecret
    assert _SECRET not in payload["plain"]


def test_secret_anonymizer_cache_ignores_str_subclass_equality():
    """A `str` subclass that equals a cached string is still masked from its own text."""
    rules = [StringNodeRule(pattern=re.compile("DEMO"), replace="demo")]
    redact = create_secret_anonymizer(cache=True, extra_rules=rules)
    lower, upper = "api_key=abcdefgh", "API_KEY=ABCDEFGH"
    # Cache both an unchanged string and a changed one as plain `str`.
    assert redact({"a": "plain text", "b": lower}) == {"a": "plain text", "b": f"api_key={SECRET_PLACEHOLDER}"}
    payload = _assert_same(
        lambda: {"a": _AnyCase("PLAIN TEXT"), "b": _AnyCase(upper), "c": _AnyCase("DEMO")},
        redact,
        create_secret_anonymizer(extra_rules=rules, cache=False),
    )
    assert str(payload["b"]) == f"API_KEY={SECRET_PLACEHOLDER}"
    assert str(payload["c"]) == "demo"


@pytest.mark.parametrize("entry_limit", ["4", None, "", "oops", "0", "-1"])
def test_secret_anonymizer_cache_stays_within_bounds(monkeypatch: pytest.MonkeyPatch, entry_limit: Optional[str]):
    """The cache drops its oldest entries, by count and by masked text held."""
    if entry_limit is None:
        monkeypatch.delenv("LANGSMITH_SECRET_ANONYMIZER_CACHE_MAX_ENTRIES", raising=False)
    else:
        monkeypatch.setenv("LANGSMITH_SECRET_ANONYMIZER_CACHE_MAX_ENTRIES", entry_limit)
    monkeypatch.setattr(anonymizer_module, "_CACHE_MAX_ENTRIES", 8 if entry_limit == "4" else 4)
    monkeypatch.setattr(anonymizer_module, "_CACHE_MAX_CHARS", 100)
    impl = anonymizer_module._CachedRuleAnonymizer(list(DEFAULT_SECRET_RULES), max_depth=24)
    cache = impl._cache
    key = anonymizer_module._cache_key

    impl.anonymize([f"string {i}" for i in range(10)])
    assert list(cache) == [key(f"string {i}") for i in range(6, 10)]
    # A string that no rule changes stores no text.
    assert impl._chars == 0

    # A hit makes a string the most recent, so it outlives a newer one.
    impl.anonymize(["string 6", "string 10"])
    assert list(cache) == [key("string 8"), key("string 9"), key("string 6"), key("string 10")]

    # Each masked form is 32 characters, so the budget holds three of them.
    masked = f"export API_KEY={SECRET_PLACEHOLDER}"
    changed = [f"{_ASSIGNMENT}{i}" for i in range(4)]
    assert impl.anonymize(list(changed)) == [masked] * 4
    assert list(cache) == [key(value) for value in changed[1:]]
    assert impl._chars == 3 * len(masked)

    # A masked form larger than the whole budget is never stored.
    monkeypatch.setattr(anonymizer_module, "_CACHE_MAX_CHARS", 10)
    small = anonymizer_module._CachedRuleAnonymizer(list(DEFAULT_SECRET_RULES), max_depth=24)
    for _ in range(2):
        assert small.anonymize([_ASSIGNMENT, "plain"]) == [masked, "plain"]
    assert list(small._cache) == [key("plain")]
    assert small._chars == 0


def test_secret_anonymizer_cache_holds_no_original_text():
    """The cache keeps digests and redacted text, never a string as it arrived."""
    impl = anonymizer_module._CachedRuleAnonymizer(list(DEFAULT_SECRET_RULES), max_depth=24)
    payload = _history(5)
    originals = {node["value"] for node in _extract_string_nodes(_history(5), {"max_depth": 24})}
    impl.anonymize(payload)

    assert len(impl._cache) == len(originals)
    assert all(type(digest) is bytes and len(digest) == 32 for digest in impl._cache)
    kept = [masked for masked in impl._cache.values() if masked is not None]
    assert kept
    assert not originals.intersection(kept)
    assert not any(_SECRET in masked for masked in kept)


def test_cached_secret_anonymizer_accepts_lone_surrogates():
    """`json.loads` can produce a lone surrogate, which plain UTF-8 cannot encode."""
    text = '{"a": "\\ud800 plain", "b": "\\ud800 api_key=abcdefgh", "c": "\\udfff plain"}'
    redact = create_secret_anonymizer(cache=True)
    for _ in range(2):
        payload = _assert_same(lambda: json.loads(text), redact, create_secret_anonymizer(cache=False))
    assert payload["b"] == f"\ud800 api_key={SECRET_PLACEHOLDER}"


def test_secret_anonymizer_cache_is_shared_across_threads(monkeypatch: pytest.MonkeyPatch):
    """Calls from several threads share one small cache without changing output."""
    monkeypatch.setattr(anonymizer_module, "_CACHE_MAX_ENTRIES", 4)
    redact = create_secret_anonymizer(cache=True)
    expected = create_secret_anonymizer(cache=False)(_history(5))
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(lambda _: redact(_history(5)), range(40)))
    assert all(result == expected for result in results)


def test_cached_secret_anonymizer_is_a_plain_function():
    """It can be deep-copied with whatever holds it, as the uncached one can."""
    for anonymizer in (create_secret_anonymizer(), create_secret_anonymizer(cache=False)):
        assert copy.deepcopy(anonymizer) is anonymizer
