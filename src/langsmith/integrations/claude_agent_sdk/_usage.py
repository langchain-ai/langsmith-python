"""Token usage utilities for Claude Agent SDK.

Normalizes raw Anthropic usage dicts into the canonical ``usage_metadata``
format expected by LangSmith.  The key Anthropic-specific behavior is that
cache tokens (``cache_read_input_tokens`` and ``cache_creation_input_tokens``)
are **additive** — they are *not* included in the raw ``input_tokens`` value,
so they must be summed in.

The canonical shape matches the JS LangSmith SDK's ``createUsageMetadata``:

.. code-block:: json

   {
     "input_tokens": 21400,
     "output_tokens": 7,
     "total_tokens": 21407,
     "input_token_details": {
       "cache_read": 21375,
       "ephemeral_5m_input_tokens": 0,
       "ephemeral_1hr_input_tokens": 0
     }
   }
"""

import json
import logging
import re
from pathlib import Path
from typing import Any, Optional

logger = logging.getLogger(__name__)


def _to_int(value: Any) -> int:
    try:
        return int(value)
    except (ValueError, TypeError):
        return 0


def extract_usage_metadata(usage: Any) -> dict[str, Any]:
    """Normalize a raw Anthropic usage dict into canonical ``usage_metadata``.

    Anthropic cache tokens are **additive**: ``cache_read_input_tokens`` and
    ``cache_creation_input_tokens`` are not included in the raw
    ``input_tokens``, so we sum them in to get the true input total.
    """
    if not usage:
        return {}

    get = usage.get if isinstance(usage, dict) else lambda k, d=None: getattr(usage, k, d)

    raw_input = _to_int(get("input_tokens"))
    output_tokens = _to_int(get("output_tokens"))

    # Build input_token_details from cache fields
    input_token_details: dict[str, int] = {}

    cache_read = _to_int(get("cache_read_input_tokens"))
    if cache_read:
        input_token_details["cache_read"] = cache_read

    # Structured cache_creation (with ephemeral breakdown) takes precedence
    # over the flat cache_creation_input_tokens field.
    cache_creation = get("cache_creation")
    if isinstance(cache_creation, dict):
        eph_5m = _to_int(cache_creation.get("ephemeral_5m_input_tokens"))
        eph_1h = _to_int(cache_creation.get("ephemeral_1h_input_tokens"))
        if eph_5m:
            input_token_details["ephemeral_5m_input_tokens"] = eph_5m
        if eph_1h:
            input_token_details["ephemeral_1hr_input_tokens"] = eph_1h
    else:
        # Flat/legacy field — assume 5-minute cache
        flat_cache_create = _to_int(get("cache_creation_input_tokens"))
        if flat_cache_create:
            input_token_details["ephemeral_5m_input_tokens"] = flat_cache_create

    # Sum cache tokens into input_tokens (Anthropic cache tokens are additive)
    cache_token_sum = sum(input_token_details.values())
    adjusted_input = raw_input + cache_token_sum
    total_tokens = adjusted_input + output_tokens

    meta: dict[str, Any] = {
        "input_tokens": adjusted_input,
        "output_tokens": output_tokens,
        "total_tokens": total_tokens,
    }
    if input_token_details:
        meta["input_token_details"] = input_token_details

    return meta


def read_usage_and_stop_reasons_from_transcript(
    file_path: str,
) -> tuple[dict[str, dict[str, Any]], dict[str, str]]:
    """Read a JSONL transcript and return final usage and stop reason per id.

    The Claude SDK streams assistant messages as multiple JSONL chunks
    with the same ``message.id``.  Only the final chunk (where
    ``stop_reason`` is set) has accurate ``output_tokens``.

    A single cheap pass, deliberately: this runs after every
    ``receive_response`` over a transcript that grows for the whole session.
    :func:`read_llm_turns_from_transcript` returns the same two fields but
    also builds a conversation history copy per turn, so it stays reserved
    for subagent transcripts, where that history is actually needed.

    Returns:
        ``({message_id: usage_metadata}, {message_id: stop_reason})``.  Ids
        missing either field are absent from the corresponding dict.
    """
    try:
        path = Path(file_path)
        if not path.exists():
            return {}, {}

        # Collect the last value seen per message_id — the final chunk
        # (with stop_reason set) overwrites earlier partials.
        raw_usage: dict[str, dict[str, Any]] = {}
        stop_reasons: dict[str, str] = {}
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    data = json.loads(line)
                except (json.JSONDecodeError, ValueError):
                    continue
                if data.get("type") != "assistant":
                    continue
                msg = data.get("message", {})
                msg_id = msg.get("id")
                if not msg_id:
                    continue
                # Always overwrite — later chunks have better counts, and
                # the final chunk is the one carrying the stop reason.
                if usage := msg.get("usage"):
                    raw_usage[msg_id] = usage
                if stop_reason := msg.get("stop_reason"):
                    stop_reasons[msg_id] = str(stop_reason)

        usage_by_id = {mid: extract_usage_metadata(u) for mid, u in raw_usage.items()}
        return usage_by_id, stop_reasons
    except (OSError, UnicodeDecodeError) as e:
        logger.debug(f"Could not read transcript {file_path}: {e}")
        return {}, {}


def read_llm_turns_from_transcript(
    file_path: str,
) -> list[dict[str, Any]]:
    """Read final LLM turns from a JSONL transcript.

    Each API request produces two assistant entries in the transcript
    (a streaming partial and a final completion) sharing the same
    ``message.id``.  Only the **final** entry (with ``stop_reason`` set)
    is returned.

    Returns a list of dicts ordered by appearance, each containing::

        {
            "message_id": str,
            "model": str,
            "content": list[dict],  # Anthropic content blocks
            "stop_reason": str,  # "end_turn" or "tool_use"
            "usage": dict,  # raw Anthropic usage dict
            "timestamp": str | None,  # ISO 8601 timestamp
            "input_messages": list[dict],  # preceding conversation messages
        }
    """
    try:
        path = Path(file_path)
        if not path.exists():
            return []

        # Single pass: build a running conversation history so each
        # assistant turn gets the full message context the API saw.
        # Tool result blocks are formatted as role:"tool" messages.
        entries_by_id: dict[str, dict[str, Any]] = {}
        conversation: list[dict[str, Any]] = []
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    data = json.loads(line)
                except (json.JSONDecodeError, ValueError):
                    continue

                entry_type = data.get("type")

                if entry_type == "user":
                    msg = data.get("message", {})
                    content = msg.get("content")
                    if content is None:
                        continue
                    # Detect tool_result blocks and format as tool
                    # messages, matching the live stream formatting.
                    if isinstance(content, list) and content:
                        is_tool_result = any(isinstance(b, dict) and b.get("type") == "tool_result" for b in content)
                        if is_tool_result:
                            for block in content:
                                if isinstance(block, dict) and block.get("type") == "tool_result":
                                    conversation.append(
                                        {
                                            "role": "tool",
                                            "content": block.get("content", ""),
                                            "tool_call_id": block.get("tool_use_id"),
                                        }
                                    )
                            continue
                    conversation.append({"role": "user", "content": content})
                    continue

                if entry_type != "assistant":
                    continue

                msg = data.get("message", {})
                msg_id = msg.get("id")
                if not msg_id:
                    continue
                # Always overwrite — the final entry (with stop_reason)
                # comes last for each message_id.
                entries_by_id[msg_id] = {
                    "message_id": msg_id,
                    "model": msg.get("model"),
                    "content": msg.get("content", []),
                    "stop_reason": msg.get("stop_reason"),
                    "usage": msg.get("usage"),
                    "timestamp": data.get("timestamp"),
                    # Full conversation history up to this turn.
                    "input_messages": list(conversation),
                }
                # Add completed assistant content to conversation
                # so subsequent turns see it.
                if msg.get("stop_reason"):
                    conversation.append(
                        {
                            "role": "assistant",
                            "content": msg.get("content", []),
                        }
                    )

        # Only return final entries (stop_reason is set).
        return [e for e in entries_by_id.values() if e.get("stop_reason")]
    except (OSError, UnicodeDecodeError) as e:
        logger.debug(f"Could not read transcript {file_path}: {e}")
        return []


def read_hook_outputs_from_transcript(
    file_path: str,
    *,
    last_prompt_only: bool = False,
    message_ids: Optional[set[str]] = None,
) -> list[dict[str, Any]]:
    """Read the text hooks gave Claude from a JSONL transcript.

    The CLI saves each hook's ``additionalContext`` as an ``attachment``
    entry carrying the hook event and, for tool hooks, the tool call id. A
    hook that blocks (exit code 2) is saved with the message Claude gets
    instead: as an attachment, as the refused tool's result (``PreToolUse``),
    or as a "Stop hook feedback" note. A hook that fails without blocking
    gives Claude nothing.

    Args:
        file_path: Path of the transcript.
        last_prompt_only: Keep only the hooks of the last user prompt. The
            main transcript grows for the whole session, while a trace covers
            one prompt. Hooks that ran before the first prompt, and a
            ``SessionStart`` right before a later one, count as part of it.

        message_ids: With ``last_prompt_only``, ids of the response's assistant
            messages. The prompt that holds one of them is the last one read:
            the CLI can save the next prompt before the response is closed.

    Returns:
        ``[{"name": event, "output": text, "tool_use_id": id or None}]`` in
        transcript order.
    """
    return scan_hook_outputs(file_path, last_prompt_only=last_prompt_only, message_ids=message_ids)[0]


_SCAN_HEAD_BYTES = 128

# (byte offset, prompt id there, first bytes of the line at that offset)
ScanStart = tuple[int, Optional[str], bytes]


def scan_hook_outputs(
    file_path: str,
    *,
    last_prompt_only: bool = False,
    message_ids: Optional[set[str]] = None,
    start: Optional[ScanStart] = None,
) -> tuple[list[dict[str, Any]], Optional[ScanStart]]:
    """:func:`read_hook_outputs_from_transcript`, resumable.

    Also returns where a later scan of the same file can start and give the
    same result: just before the last prompt, or ``None`` when that is the
    start of the file. Pass it back as ``start``. The CLI only appends to a
    transcript; if the line at the saved offset is no longer the same, the
    file is read from the start.
    """
    hooks: list[dict[str, Any]] = []
    seen_prompt = False
    in_response = False  # a message of ``message_ids`` was read
    cut: Optional[int] = None  # len(hooks) where a later prompt starts
    prompt_id: Optional[str] = None
    since_message = 0  # len(hooks) at the last user or assistant entry
    offset = 0  # bytes read so far
    after_message = (0, prompt_id)  # offset and prompt id after that entry
    after_head = b""  # first bytes of the line that follows it
    want_head = False
    resume_at: Optional[ScanStart] = None
    try:
        path = Path(file_path)
        if not path.exists():
            return [], None
        with open(path, "rb") as f:
            if start is not None:
                f.seek(start[0])
                if start[2] and f.read(len(start[2])) == start[2]:
                    # Everything before is an earlier prompt, dropped anyway.
                    offset, prompt_id, after_head = start
                    seen_prompt, resume_at, after_message = True, start, (offset, prompt_id)
                f.seek(offset)
            for raw in f:
                if want_head:
                    after_head, want_head = raw[:_SCAN_HEAD_BYTES], False
                offset += len(raw)
                line = raw.strip()
                if not line:
                    continue
                try:
                    data = json.loads(line)
                except (json.JSONDecodeError, ValueError):
                    continue
                if not isinstance(data, dict):
                    continue

                feedback = _hook_feedback(data)
                if feedback:
                    # A note inside the current prompt, not a new one.
                    hooks.append(feedback)
                    continue

                if data.get("type") in ("user", "assistant"):
                    hooks.extend(_tool_denials_by_hooks(data))
                    # A tool result can already carry the id of a prompt queued
                    # while its tool ran; it still belongs to the current one.
                    if data["type"] == "user" and not _is_tool_result(data):
                        if last_prompt_only and _starts_new_prompt(data, prompt_id):
                            if in_response:
                                # Past this response, unless one of its
                                # messages follows: a prompt queued mid-response
                                # that the CLI folded into it.
                                cut = len(hooks) if cut is None else cut
                            elif seen_prompt:
                                # Drop the previous prompt's hooks. A
                                # SessionStart written since its last message
                                # belongs to this prompt (resumed session).
                                hooks = [h for h in hooks[since_message:] if h["name"] == "SessionStart"]
                                resume_at = (*after_message, after_head)
                            seen_prompt = True
                        prompt_id = data.get("promptId") or prompt_id
                    elif data["type"] == "assistant" and message_ids:
                        message = data.get("message")
                        if isinstance(message, dict) and message.get("id") in message_ids:
                            in_response, cut = True, None
                    since_message = len(hooks)
                    after_message = (offset, prompt_id)
                    want_head = True
                    continue

                hooks.extend(_attachment_hooks(data))
        return (hooks if cut is None else hooks[:cut]), resume_at
    except OSError as e:
        logger.debug(f"Could not read transcript {file_path}: {e}")
        return [], None


def read_new_tool_hooks(file_path: str, offset: int) -> tuple[list[dict[str, Any]], int]:
    """Read the hook outputs that carry an id from the lines after *offset*.

    For the read at each turn of a response: a tool hook carries its tool call
    id, so no prompt has to be found and each line is read once. Returns the
    hooks and the offset to pass next time. A line still being written is
    left for the next read; a file shorter than *offset* is read from the
    start.
    """
    hooks: list[dict[str, Any]] = []
    try:
        path = Path(file_path)
        if not path.exists():
            return [], offset
        with open(path, "rb") as f:
            if offset > path.stat().st_size:
                offset = 0
            f.seek(offset)
            for raw in f:
                if not raw.endswith(b"\n"):
                    break
                offset += len(raw)
                # Skip the JSON parsing of the other entries, mostly messages.
                if b'"attachment"' not in raw and b'"toolDenialKind"' not in raw:
                    continue
                try:
                    data = json.loads(raw)
                except (json.JSONDecodeError, ValueError):
                    continue
                if isinstance(data, dict):
                    found = _tool_denials_by_hooks(data) + _attachment_hooks(data)
                    hooks.extend(h for h in found if h["tool_use_id"])
    except OSError as e:
        logger.debug(f"Could not read transcript {file_path}: {e}")
    return hooks, offset


def _attachment_hooks(entry: dict[str, Any]) -> list[dict[str, Any]]:
    """Hook outputs of a transcript ``attachment`` entry."""
    attachment = entry.get("attachment")
    if entry.get("type") != "attachment" or not isinstance(attachment, dict):
        return []
    if attachment.get("type") == "hook_additional_context":
        texts = attachment.get("content")
    elif attachment.get("type") == "async_hook_response":
        # A hook that answered after the agent had moved on. The entry names
        # no tool call, so it ends up on the root run.
        response = attachment.get("response")
        specific = response.get("hookSpecificOutput") if isinstance(response, dict) else None
        texts = specific.get("additionalContext") if isinstance(specific, dict) else None
    elif attachment.get("type") == "hook_blocking_error":
        blocking = attachment.get("blockingError")
        texts = blocking.get("blockingError") if isinstance(blocking, dict) else None
    else:
        return []

    # ``hookName`` is "PreToolUse:Bash" for tool hooks.
    name = attachment.get("hookEvent") or str(attachment.get("hookName") or "").split(":")[0]
    tool_use_id = attachment.get("toolUseID")
    return [
        {"name": str(name), "output": text, "tool_use_id": tool_use_id if isinstance(tool_use_id, str) else None}
        for text in (texts if isinstance(texts, list) else [texts])
        if name and isinstance(text, str) and text
    ]


# "Stop hook feedback:\n<message>": what Claude gets when a hook blocks it from
# stopping with plain text (exit code 2).
_HOOK_FEEDBACK = re.compile(r"(\w+) hook feedback:\n(.+)", re.DOTALL)
# "PreToolUse:Bash hook error: <message>": the result of a tool a hook refused.
_HOOK_DENIAL = re.compile(r"(\w+):\S+ hook error: ")


def _hook_feedback(entry: dict[str, Any]) -> Optional[dict[str, Any]]:
    """The hook output of a ``user`` note that carries a hook's blocking message.

    The CLI's hook summary entries are not used: they also list the errors of
    hooks that failed without blocking, which Claude never gets.
    """
    if entry.get("type") != "user" or not entry.get("isMeta"):
        return None
    message = entry.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    match = _HOOK_FEEDBACK.match(content) if isinstance(content, str) else None
    return {"name": match[1], "output": match[2], "tool_use_id": None} if match else None


def _tool_denials_by_hooks(entry: dict[str, Any]) -> list[dict[str, Any]]:
    """Hook outputs of a tool result that a hook refused (exit code 2, plain text).

    The CLI saves the hook's message as the tool result, not as an attachment.
    """
    if not entry.get("toolDenialKind") or not _is_tool_result(entry):
        return []
    denials = []
    for block in entry["message"]["content"]:
        content = block.get("content") if isinstance(block, dict) and block.get("type") == "tool_result" else None
        match = _HOOK_DENIAL.match(content) if isinstance(content, str) else None
        if match:
            denials.append({"name": match[1], "output": content, "tool_use_id": block.get("tool_use_id")})
    return denials


def _is_tool_result(entry: dict[str, Any]) -> bool:
    """Whether a transcript ``user`` entry holds tool results, not a prompt."""
    message = entry.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    return isinstance(content, list) and any(isinstance(b, dict) and b.get("type") == "tool_result" for b in content)


def _starts_new_prompt(entry: dict[str, Any], prompt_id: Optional[str]) -> bool:
    """Whether a transcript ``user`` entry that is not a tool result opens a new prompt.

    Every ``user`` entry of one prompt carries its ``promptId``: the prompt
    and the notes the CLI adds mid-turn (interrupt marker, compaction
    summary). Transcripts without it fall back to the content.
    """
    entry_prompt_id = entry.get("promptId")
    if entry_prompt_id:
        return entry_prompt_id != prompt_id
    if entry.get("isMeta") or entry.get("isCompactSummary"):
        return False
    message = entry.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    return isinstance(content, str) or (isinstance(content, list) and bool(content))
