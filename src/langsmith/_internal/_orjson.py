"""Stubs for orjson operations, compatible with PyPy via a json fallback."""

try:
    from meteorjson import (
        OPT_NON_STR_KEYS,
        OPT_PASSTHROUGH_SUBCLASS,
        OPT_SERIALIZE_DATACLASS,
        OPT_SERIALIZE_NUMPY,
        OPT_SERIALIZE_UUID,
        Fragment,
        JSONDecodeError,
        dumps,
        loads,
    )

except ImportError:
    import dataclasses
    import json
    import uuid
    from typing import Any, Callable, Optional, Union

    from langsmith.secret import _redact_secrets

    DefaultFunc = Optional[Callable[[Any], Any]]

    OPT_NON_STR_KEYS = 1
    OPT_SERIALIZE_DATACLASS = 2
    OPT_SERIALIZE_NUMPY = 4
    OPT_SERIALIZE_UUID = 8
    OPT_PASSTHROUGH_SUBCLASS = 16

    class Fragment:  # type: ignore
        def __init__(self, payloadb: bytes):
            self.payloadb = payloadb

    from json import JSONDecodeError  # type: ignore

    def _validate_fragment(fragment: Fragment) -> str:
        payload = fragment.payloadb.decode("utf-8")  # type: ignore[attr-defined]
        # Confirm payload is a single complete JSON value before embedding it raw.
        json.loads(payload)
        return payload

    def _encode_key(key: Any) -> str:
        if isinstance(key, str):
            return json.dumps(key)
        if isinstance(key, bool):
            return '"true"' if key else '"false"'
        if key is None:
            return '"null"'
        if isinstance(key, int):
            return json.dumps(str(int(key)))
        if isinstance(key, float):
            return json.dumps(str(float(key)))
        raise TypeError(f"keys must be str, int, float, bool or None, not {type(key).__name__}")

    def dumps(
        obj: Any,
        /,
        default: DefaultFunc = None,
        option: Optional[int] = None,
    ) -> bytes:
        # for now, don't do anything for this case because `json.dumps`
        # automatically encodes non-str keys as str by default, unlike orjson
        # enable_non_str_keys = bool(option & OPT_NON_STR_KEYS)
        if option is None:
            option = 0

        enable_serialize_numpy = bool(option & OPT_SERIALIZE_NUMPY)
        enable_serialize_dataclass = bool(option & OPT_SERIALIZE_DATACLASS)
        enable_serialize_uuid = bool(option & OPT_SERIALIZE_UUID)

        def encode(value: Any, seen: set[int]) -> str:
            if isinstance(value, Fragment):
                return _validate_fragment(value)
            if value is None or isinstance(value, (str, int, float, bool)):
                return json.dumps(value)

            marker = id(value)
            if isinstance(value, dict):
                if marker in seen:
                    raise ValueError("Circular reference detected")
                seen.add(marker)
                try:
                    items = [f"{_encode_key(k)}: {encode(v, seen)}" for k, v in value.items()]
                finally:
                    seen.remove(marker)
                return "{" + ", ".join(items) + "}"

            if isinstance(value, (list, tuple)):
                if marker in seen:
                    raise ValueError("Circular reference detected")
                seen.add(marker)
                try:
                    items = [encode(item, seen) for item in value]
                finally:
                    seen.remove(marker)
                return "[" + ", ".join(items) + "]"

            if marker in seen:
                raise ValueError("Circular reference detected")
            resolved: Any
            if enable_serialize_uuid and isinstance(value, uuid.UUID):
                resolved = str(value)
            elif enable_serialize_numpy and hasattr(value, "tolist"):
                # even objects like np.uint16(15) have a .tolist() function
                resolved = value.tolist()
            elif enable_serialize_dataclass and dataclasses.is_dataclass(value) and not isinstance(value, type):
                resolved = dataclasses.asdict(value)
            elif default is not None:
                resolved = default(value)
            else:
                raise TypeError(f"Object of type {type(value).__name__} is not JSON serializable")
            # `resolved` is re-encoded natively, so it needs masking too.
            seen.add(marker)
            try:
                return encode(_redact_secrets(resolved), seen)
            finally:
                seen.remove(marker)

        return encode(_redact_secrets(obj), set()).encode("utf-8")

    def loads(payload: Union[bytes, bytearray, memoryview, str], /) -> Any:
        if isinstance(payload, memoryview):
            payload = payload.tobytes()
        return json.loads(payload)


__all__ = [
    "loads",
    "dumps",
    "Fragment",
    "JSONDecodeError",
    "OPT_SERIALIZE_NUMPY",
    "OPT_SERIALIZE_DATACLASS",
    "OPT_SERIALIZE_UUID",
    "OPT_NON_STR_KEYS",
    "OPT_PASSTHROUGH_SUBCLASS",
]
