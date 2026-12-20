from __future__ import annotations

import dataclasses
import importlib.util
import json
import pathlib
import sys
import uuid
from enum import Enum
from types import ModuleType
from typing import Any

import pytest

from langsmith.secret import LANGSMITH_SECRET_MASK, LangSmithSecret

_ORJSON_PATH = pathlib.Path(__file__).resolve().parents[2] / "src" / "langsmith" / "_internal" / "_orjson.py"


def _load_fallback_orjson(monkeypatch: pytest.MonkeyPatch) -> ModuleType:
    monkeypatch.setitem(sys.modules, "meteorjson", None)
    spec = importlib.util.spec_from_file_location("_langsmith_orjson_fallback_test", _ORJSON_PATH)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_nested_fragments_in_dicts_lists_and_batches(monkeypatch: pytest.MonkeyPatch) -> None:
    codec = _load_fallback_orjson(monkeypatch)
    inputs = codec.Fragment(b'{"n":1,"big":123456789012345678901234567890}')
    run = codec.dumps({"inputs": inputs, "tags": ("a", codec.Fragment(b'{"nested":true}'))})
    body = codec.dumps({"post": [codec.Fragment(run)]})

    assert json.loads(body) == {
        "post": [
            {
                "inputs": {"n": 1, "big": 123456789012345678901234567890},
                "tags": ["a", {"nested": True}],
            }
        ]
    }
    assert b"123456789012345678901234567890" in body


def test_root_fragment_and_default_returning_fragment(monkeypatch: pytest.MonkeyPatch) -> None:
    codec = _load_fallback_orjson(monkeypatch)
    assert codec.dumps(codec.Fragment(b'{"ok":true}')) == b'{"ok":true}'

    class Wrapper:
        pass

    result = codec.dumps(
        {"item": Wrapper()},
        default=lambda obj: codec.Fragment(b"[1,2]") if isinstance(obj, Wrapper) else obj,
    )
    assert json.loads(result) == {"item": [1, 2]}


@pytest.mark.parametrize("bad_payload", [b"", b'{"a":', b"1 2", b"\xff"])
def test_invalid_fragment_is_rejected(monkeypatch: pytest.MonkeyPatch, bad_payload: bytes) -> None:
    codec = _load_fallback_orjson(monkeypatch)
    with pytest.raises((json.JSONDecodeError, UnicodeDecodeError)):
        codec.dumps({"post": [codec.Fragment(bad_payload)]})


def test_preserves_secret_masking_options_and_non_str_keys(monkeypatch: pytest.MonkeyPatch) -> None:
    codec = _load_fallback_orjson(monkeypatch)

    class Color(str, Enum):
        RED = "red"

    class Code(int, Enum):
        OK = 200

    @dataclasses.dataclass
    class Payload:
        token: str
        uid: uuid.UUID

    uid = uuid.uuid4()
    secret = LangSmithSecret("super-secret-value")
    data: dict[Any, Any] = {
        "fragment": codec.Fragment(b'{"x":1}'),
        "secret": secret,
        "payload": Payload(token=secret, uid=uid),
        True: "bool",
        None: "none",
        Color.RED: "color",
        Code.OK: "code",
    }
    encoded = codec.dumps(
        data,
        option=codec.OPT_SERIALIZE_DATACLASS | codec.OPT_SERIALIZE_UUID | codec.OPT_NON_STR_KEYS,
    )
    assert b"super-secret-value" not in encoded
    assert json.loads(encoded) == {
        "fragment": {"x": 1},
        "secret": LANGSMITH_SECRET_MASK,
        "payload": {"token": LANGSMITH_SECRET_MASK, "uid": str(uid)},
        "true": "bool",
        "null": "none",
        "red": "color",
        "200": "code",
    }


def test_detects_circular_reference_through_default(monkeypatch: pytest.MonkeyPatch) -> None:
    codec = _load_fallback_orjson(monkeypatch)

    class SelfRef:
        pass

    node = SelfRef()
    with pytest.raises(ValueError, match="Circular reference"):
        codec.dumps(node, default=lambda obj: {"self": obj})
