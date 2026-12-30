"""Message serialization for Google ADK."""

from __future__ import annotations

import base64
import functools
import hashlib
import importlib
import itertools
import json
from collections import defaultdict, deque
from typing import Any, Callable, Optional


def convert_adk_content_to_langsmith(content: Any) -> list[dict[str, Any]]:
    """Convert ADK Content/Part objects to serializable format."""
    if content is None:
        return []
    if hasattr(content, "parts"):
        parts = content.parts
    elif isinstance(content, list):
        parts = content
    else:
        return [_serialize_part(content)]
    return [_serialize_part(part) for part in parts if part is not None]


def _serialize_part(part: Any) -> dict[str, Any]:
    """Serialize a single Part."""
    if isinstance(part, dict):
        return part

    if hasattr(part, "inline_data") and part.inline_data:
        data = getattr(part.inline_data, "data", None)
        mime_type = getattr(part.inline_data, "mime_type", "application/octet-stream")
        if data is not None:
            encoded = base64.b64encode(data).decode("utf-8") if isinstance(data, bytes) else str(data)
            return {"type": "image", "data": encoded, "mime_type": mime_type}

    if hasattr(part, "file_data") and part.file_data:
        return {
            "type": "file",
            "file_uri": getattr(part.file_data, "file_uri", None),
            "mime_type": getattr(part.file_data, "mime_type", None),
        }

    if hasattr(part, "function_call") and part.function_call:
        fc = part.function_call
        call: dict[str, Any] = {
            "type": "tool_use",
            "name": getattr(fc, "name", "unknown"),
            "input": dict(getattr(fc, "args", None) or {}),
        }
        if call_id := getattr(fc, "id", None):
            call["id"] = str(call_id)
        return call

    if hasattr(part, "function_response") and part.function_response:
        fr = part.function_response
        result: dict[str, Any] = {
            "type": "tool_result",
            "name": getattr(fr, "name", "unknown"),
            "content": _safe_serialize(getattr(fr, "response", None)),
        }
        if result_id := getattr(fr, "id", None):
            result["tool_use_id"] = str(result_id)
        return result

    if getattr(part, "thought", None):
        if getattr(part, "text", None):
            return {"type": "thinking", "thinking": str(part.text)}
        return {"type": "thought_signature"}

    if hasattr(part, "text") and part.text is not None:
        return {"type": "text", "text": str(part.text)}

    if hasattr(part, "executable_code") and part.executable_code:
        code = part.executable_code
        return {
            "type": "executable_code",
            "language": getattr(code, "language", "python"),
            "code": getattr(code, "code", ""),
        }

    if hasattr(part, "code_execution_result") and part.code_execution_result:
        result = part.code_execution_result
        return {
            "type": "code_execution_result",
            "outcome": getattr(result, "outcome", "unknown"),
            "output": getattr(result, "output", ""),
        }

    if getattr(part, "thought", None) is not None or getattr(part, "thought_signature", None):
        # A thought with no text, such as a bare thought signature.
        return {"type": "thought_signature"}

    return _safe_serialize(part)


def _safe_serialize(obj: Any) -> Any:
    """Safely serialize an object to JSON-compatible format."""
    if obj is None or isinstance(obj, (str, int, float, bool)):
        return obj
    if isinstance(obj, bytes):
        return base64.b64encode(obj).decode("utf-8")
    if isinstance(obj, dict):
        return {k: _safe_serialize(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_safe_serialize(item) for item in obj]
    if hasattr(obj, "model_dump"):
        try:
            return obj.model_dump()
        except Exception:
            pass
    if hasattr(obj, "__dict__"):
        try:
            return {k: _safe_serialize(v) for k, v in obj.__dict__.items()}
        except Exception:
            pass
    return str(obj)


def _tool_part(part: Any) -> Optional[tuple[str, Any, Any]]:
    fc = getattr(part, "function_call", None)
    if fc is not None:
        return "call", fc, getattr(fc, "args", None)
    fr = getattr(part, "function_response", None)
    if fr is not None:
        return "result", fr, getattr(fr, "response", None)
    return None


def _payload_key(payload: Any) -> str:
    try:
        return json.dumps(payload or {}, sort_keys=True, default=str)
    except Exception:
        return repr(payload)


class ToolIdState:
    """Shared tool call id numbering for one LLM call.

    ADK strips the ``adk-`` ids it assigns from the copies of session events it
    sends to the model. ``prime`` matches each stripped call or result in the
    request back to a session entry, only when the match is unambiguous: by the
    ``args``/``response`` object the copy shares with the session event, by a
    name and payload no other session entry has, or by pairing a call with the
    result that answers it. Anything else keeps a fallback id.
    """

    def __init__(self, session_events: Any = None) -> None:
        self._fallback_ids = itertools.count()
        self._unanswered: dict[str, deque[str]] = defaultdict(deque)
        self._entries: list[tuple[str, str, Any, str]] = []
        self._by_payload: dict[int, list[int]] = defaultdict(list)
        self._by_value: Optional[dict[tuple[str, str, str], list[str]]] = None
        self._known: dict[tuple[str, str, str], int] = {}
        self._resolved: dict[int, str] = {}
        for event in session_events or []:
            for part in getattr(getattr(event, "content", None), "parts", None) or []:
                if (found := _tool_part(part)) is None:
                    continue
                kind, obj, payload = found
                native_id = getattr(obj, "id", None)
                if not str(native_id or "").startswith(_ADK_ID_PREFIX):
                    # ADK strips only the ids it generated.
                    continue
                name = str(getattr(obj, "name", None) or "")
                if payload is not None:
                    self._by_payload[id(payload)].append(len(self._entries))
                self._entries.append((kind, name, payload, str(native_id)))
                self._known.setdefault((kind, name, str(native_id)), len(self._entries))

    def _by_shared_payload(self, kind: str, name: str, payload: Any) -> Optional[str]:
        if payload is None:
            return None
        ids = {
            self._entries[i][3]
            for i in self._by_payload.get(id(payload), [])
            if self._entries[i][:2] == (kind, name) and self._entries[i][2] is payload
        }
        return ids.pop() if len(ids) == 1 else None

    def _equal_payload_ids(self, key: tuple[str, str, str]) -> list[str]:
        if self._by_value is None:
            self._by_value = defaultdict(list)
            for entry_kind, entry_name, entry_payload, native_id in self._entries:
                self._by_value[(entry_kind, entry_name, _payload_key(entry_payload))].append(native_id)
        return self._by_value.get(key, [])

    def prime(self, contents: list[Any]) -> None:
        """Resolve the session ids of the stripped calls and results in a request."""
        stripped: list[tuple[int, Any, str, str, Any]] = []
        for index, content in enumerate(contents):
            for part in getattr(content, "parts", None) or []:
                found = _tool_part(part)
                if found is None or getattr(found[1], "id", None):
                    continue
                kind, obj, payload = found
                stripped.append((index, part, kind, str(getattr(obj, "name", None) or ""), payload))

        resolved: dict[int, str] = {}
        by_value: dict[tuple[str, str, str], list[Any]] = defaultdict(list)
        for _, part, kind, name, payload in stripped:
            if native := self._by_shared_payload(kind, name, payload):
                resolved[id(part)] = native
            else:
                by_value[(kind, name, _payload_key(payload))].append(part)
        # Equal calls or results pair up in session order when the request holds
        # every one of them; otherwise which ones it holds is unknown.
        for key, parts in by_value.items():
            ids = self._equal_payload_ids(key)
            if len(ids) == len(parts):
                resolved.update((id(part), native) for part, native in zip(parts, ids))

        # A call and the result that answers it sit in adjacent contents and
        # share an id. Results need not come back in call order, so ids are
        # carried across only when the parts left unresolved are
        # interchangeable: one part, or identical calls that take their
        # partners' ids in session order.
        by_content: dict[tuple[int, str, str], list[Any]] = defaultdict(list)
        for index, part, kind, name, _ in stripped:
            by_content[(index, kind, name)].append(part)
        for (index, kind, name), parts in by_content.items():
            other_kind, other_index = ("result", index + 1) if kind == "call" else ("call", index - 1)
            partners = by_content.get((other_index, other_kind, name), [])
            if len(partners) != len(parts):
                continue
            unresolved = [part for part in parts if id(part) not in resolved]
            unused = {resolved[id(p)] for p in partners if id(p) in resolved} - {
                resolved[id(p)] for p in parts if id(p) in resolved
            }
            if len(unused) != len(unresolved) or not all((kind, name, i) in self._known for i in unused):
                continue
            payloads = {_payload_key(found[2]) for part in unresolved if (found := _tool_part(part))}
            if len(unresolved) == 1 or len(payloads) == 1:
                ordered = sorted(unused, key=lambda i: self._known[(kind, name, i)])
                resolved.update((id(part), carried) for part, carried in zip(unresolved, ordered))

        counts: dict[tuple[str, str], int] = defaultdict(int)
        for _, part, kind, _, _ in stripped:
            if id(part) in resolved:
                counts[(kind, resolved[id(part)])] += 1
        self._resolved = {
            id(part): resolved[id(part)]
            for _, part, kind, _, _ in stripped
            if id(part) in resolved and counts[(kind, resolved[id(part)])] == 1
        }

    def native_id(self, part: Any) -> Optional[str]:
        """Return the session id of a call or result whose id ADK stripped."""
        return self._resolved.get(id(part))

    def call_id(self, tool_call: dict[str, Any]) -> str:
        """Return the id of an assistant tool call, preferring the one ADK set."""
        call_id = str(tool_call.get("id") or f"ls-adk-{next(self._fallback_ids)}")
        self._unanswered[tool_call.get("name", "")].append(call_id)
        return call_id

    def result_ids(self, tool_results: list[dict[str, Any]]) -> list[str]:
        """Pair one content's parallel results with calls, in result order."""
        # A stripped result may arrive before a sibling with a known id.
        # Reserve all known matches before falling back to call order.
        ids = [str(result.get("tool_use_id") or "") for result in tool_results]
        for result, own_id in zip(tool_results, ids):
            if own_id:
                pending = self._unanswered[result.get("name", "")]
                try:
                    pending.remove(own_id)
                except ValueError:
                    pass
        for index, result in enumerate(tool_results):
            if not ids[index]:
                pending = self._unanswered[result.get("name", "")]
                if pending:
                    ids[index] = pending.popleft()
        return ids


_RELAY_PREFIX = "For context:"


@functools.lru_cache(maxsize=1)
def _relay_presenter() -> Optional[Callable[..., Any]]:
    """Return ADK's formatter for another agent's turn, if this version has one."""
    for module, name in (
        ("google.adk.flows.llm_flows.context._fencing", "_present_other_agent_message"),
        ("google.adk.flows.llm_flows.contents", "_present_other_agent_message"),
        ("google.adk.flows.llm_flows.contents", "_convert_foreign_event"),
    ):
        try:
            return getattr(importlib.import_module(module), name)
        except (ImportError, AttributeError):
            continue
    return None


_ADK_ID_PREFIX = "adk-"

_PART_FIELDS = (
    "function_call",
    "function_response",
    "inline_data",
    "file_data",
    "executable_code",
    "code_execution_result",
)


def _content_key(content: Any) -> tuple[Optional[str], ...]:
    """Key a content by its text parts and the full value of each other part."""
    key: list[Optional[str]] = []
    for part in getattr(content, "parts", None) or []:
        text = getattr(part, "text", None)
        if text is not None:
            key.append(text)
            continue
        field = next((f for f in _PART_FIELDS if getattr(part, f, None) is not None), None)
        value = getattr(part, field) if field else None
        dump = getattr(value, "model_dump", None)
        key.append(f"<{field}>{_value_key(dump(exclude_none=True) if dump else value)}")
    return tuple(key)


def _value_key(value: Any) -> str:
    """Serialize a part's value, keying bytes such as inline data by their digest."""

    def encode(item: Any) -> Any:
        if isinstance(item, (bytes, bytearray)):
            return f"<{len(item)} bytes {hashlib.blake2b(item, digest_size=16).hexdigest()}>"
        return str(item)

    try:
        return json.dumps(value, sort_keys=True, default=encode)
    except Exception:
        return repr(value)


def _is_relay(content: Any) -> bool:
    parts = getattr(content, "parts", None)
    if getattr(content, "role", None) != "user" or not parts:
        return False
    return str(getattr(parts[0], "text", None) or "").startswith(_RELAY_PREFIX)


def _has_thoughts(content: Any) -> bool:
    return any(getattr(part, "thought", None) for part in getattr(content, "parts", None) or [])


class _RelayIndex:
    """Map ADK's user-role relay of another agent's turn back to that turn.

    ADK shows an agent the turns of other agents in the same session as quoted
    user context. Converting a relay back to the original assistant turn lets
    each turn appear once, as the agent that produced it, instead of as a user
    message, with the reasoning that turn produced even when ADK left it out of
    the relay. Relays are mapped only when they equal what ADK's own formatter
    renders for session events, no user message in the session reads the same,
    and the request, leaving out caller-supplied context, holds exactly as many
    such relays as the session has events rendering that way, so they pair up
    in order.
    """

    def __init__(self, session_events: Any, agent_name: Any) -> None:
        self._events = []
        self._user_contents: list[Any] = []
        for event in session_events or []:
            content = getattr(event, "content", None)
            parts = getattr(content, "parts", None)
            author = getattr(event, "author", None)
            if not parts or author in (None, agent_name):
                continue
            if author == "user" and not any(getattr(p, "function_response", None) for p in parts):
                self._user_contents.append(content)
                continue
            self._events.append(event)

    def _by_key(self) -> dict[tuple[Optional[str], ...], list[Any]]:
        by_key: dict[tuple[Optional[str], ...], list[Any]] = defaultdict(list)
        present = _relay_presenter()
        if present is None:
            return by_key
        user_keys = {_content_key(content) for content in self._user_contents}
        for event in self._events:
            renderings = [False, True] if _has_thoughts(event.content) else [False]
            seen = set()
            for with_thoughts in renderings:
                try:
                    shown = present(event, include_thoughts=True) if with_thoughts else present(event)
                except Exception:
                    continue
                if shown is None or shown is event:
                    continue
                key = _content_key(getattr(shown, "content", None))
                if key not in seen and key not in user_keys:
                    seen.add(key)
                    by_key[key].append(event)
        return by_key

    def originals(self, contents: list[Any], transient: Any = None, user_content: Any = None) -> list[Any]:
        """Return ``contents`` with each relay replaced by the session content it was built from.

        ``transient`` holds contents the caller added to this request only, which
        are never relays. If they can't be found where ADK puts them, nothing
        is replaced.
        """
        skipped = _transient_indices(contents, list(transient or []), user_content)
        if skipped is None:
            return contents
        relays: dict[tuple[Optional[str], ...], list[int]] = defaultdict(list)
        for index, content in enumerate(contents):
            if index not in skipped and _is_relay(content):
                relays[_content_key(content)].append(index)
        if not relays or not self._events:
            return contents
        result = list(contents)
        sources = self._by_key()
        for key, indices in relays.items():
            events = sources.get(key, [])
            if len(events) == len(indices):
                for index, event in zip(indices, events):
                    result[index] = event.content
        return result


def _transient_indices(contents: list[Any], transient: list[Any], user_content: Any) -> Optional[set[int]]:
    """Find the contents ADK inserted from ``transient``, or None if they were moved or changed.

    ADK inserts them just before the last copy of the invocation's user
    content, or first when there is none.
    """
    size = len(transient)
    if not size:
        return set()
    matches = [i for i, c in enumerate(contents) if user_content is not None and c == user_content]
    start = matches[-1] - size if matches else 0
    if start >= 0 and contents[start : start + size] == transient:
        return set(range(start, start + size))
    return None


def _assistant_content(text_parts: list[str], reasoning: list[str]) -> Any:
    if not reasoning:
        return " ".join(text_parts) if text_parts else None
    blocks: list[dict[str, Any]] = [{"type": "reasoning", "reasoning": "\n".join(reasoning)}]
    if text_parts:
        blocks.append({"type": "text", "text": " ".join(text_parts)})
    return blocks


def convert_llm_request_to_messages(
    llm_request: Any,
    id_state: ToolIdState | None = None,
    session_events: Any = None,
    agent_name: Any = None,
    transient_contents: Any = None,
    user_content: Any = None,
) -> list[dict[str, Any]]:
    """Convert LlmRequest to OpenAI-compatible message format.

    ``session_events`` and ``agent_name`` let the conversion restore tool call
    ids ADK stripped and turn relays of other agents' turns back into the
    original assistant messages. ``transient_contents`` are contents the caller
    supplied for this request only (``RunConfig.model_input_context``), which
    ADK places before ``user_content``.
    """
    messages: list[dict[str, Any]] = []

    # Extract system instruction from config
    config = getattr(llm_request, "config", None)
    if config:
        sys_inst = getattr(config, "system_instruction", None)
        if sys_inst:
            messages.append({"role": "system", "content": str(sys_inst)})

    contents = getattr(llm_request, "contents", None)
    if not contents:
        return messages

    id_state = id_state or ToolIdState(session_events)
    relays = _RelayIndex(session_events, agent_name)

    contents = relays.originals(list(contents), transient_contents, user_content)
    id_state.prime(contents)
    for content in contents:
        role = getattr(content, "role", "user")
        if role == "model":
            role = "assistant"

        text_parts: list[str] = []
        reasoning: list[str] = []
        tool_calls: list[dict[str, Any]] = []
        tool_results: list[dict[str, Any]] = []

        for raw in getattr(content, "parts", None) or []:
            if raw is None:
                continue
            part = _serialize_part(raw)
            t = part.get("type") if isinstance(part, dict) else None
            if t == "thought_signature":
                continue
            if t == "thinking":
                reasoning.append(part.get("thinking", ""))
            elif t == "text":
                text_parts.append(part.get("text", ""))
            elif t == "tool_use":
                if "id" not in part and (native := id_state.native_id(raw)):
                    part = {**part, "id": native}
                tool_calls.append(part)
            elif t == "tool_result":
                if "tool_use_id" not in part and (native := id_state.native_id(raw)):
                    part = {**part, "tool_use_id": native}
                tool_results.append(part)
            else:
                text_parts.append(str(part))

        if tool_calls and role == "assistant":
            messages.append(
                {
                    "role": "assistant",
                    "content": _assistant_content(text_parts, reasoning),
                    "tool_calls": [
                        {
                            "id": id_state.call_id(tc),
                            "type": "function",
                            "function": {
                                "name": tc.get("name", ""),
                                "arguments": json.dumps(tc.get("input", {}), default=str),
                            },
                        }
                        for tc in tool_calls
                    ],
                }
            )
        elif tool_results:
            for tr, tool_call_id in zip(tool_results, id_state.result_ids(tool_results)):
                c = tr.get("content")
                message = {
                    "role": "tool",
                    "name": tr.get("name", ""),
                    "content": (json.dumps(c, default=str) if isinstance(c, dict) else str(c or "")),
                }
                if tool_call_id:
                    message["tool_call_id"] = tool_call_id
                messages.append(message)
        elif reasoning and role == "assistant":
            messages.append({"role": "assistant", "content": _assistant_content(text_parts, reasoning)})
        else:
            messages.append(
                {
                    "role": role,
                    "content": " ".join(text_parts) if text_parts else "",
                }
            )

    return messages


def has_function_calls(llm_response: Any) -> bool:
    """Check if LlmResponse contains function calls."""
    content = getattr(llm_response, "content", None)
    if not content:
        return False
    parts = convert_adk_content_to_langsmith(content)
    return any(p.get("type") == "tool_use" for p in parts)


def has_function_response_in_request(llm_request: Any) -> bool:
    """Check if LlmRequest contains function responses (tool results)."""
    for content in getattr(llm_request, "contents", None) or []:
        parts = convert_adk_content_to_langsmith(content)
        if any(p.get("type") == "tool_result" for p in parts):
            return True
    return False
