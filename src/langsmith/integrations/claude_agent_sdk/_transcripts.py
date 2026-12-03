"""Post-conversation transcript reconciliation.

After a conversation ends this module:

1. Creates LLM runs for subagent turns that were not relayed through
   the parent stream (the SDK only streams the first assistant message
   per subagent; subsequent turns are folded into the Agent tool result).

2. Patches accurate token usage and the Anthropic ``stop_reason`` onto
   all LLM runs from the JSONL transcripts (the live stream only has
   partial streaming counts, and never a stop reason).

.. note::

   The transcript JSONL format is **not a contracted API** of the Claude
   Agent SDK.  Changes to the format could silently degrade trace
   fidelity.  If the SDK begins relaying all subagent messages through
   the stream, step 1 becomes a no-op (the dedup guard skips already-
   seen ``message_id`` values).
"""

import asyncio
import logging
import os
from datetime import datetime
from typing import TYPE_CHECKING, Any, Optional

from ._hooks import SessionState, _current_session_or_default
from ._usage import (
    extract_usage_metadata,
    read_llm_turns_from_transcript,
    read_usage_and_stop_reasons_from_transcript,
)

if TYPE_CHECKING:
    from ._client import TurnLifecycle

logger = logging.getLogger(__name__)

LLM_RUN_NAME = "claude.assistant.turn"

# The CLI writes the final reply's transcript entry at about the moment it
# sends ``ResultMessage``, so the entry is normally there on the first read or
# a few milliseconds later. The bound keeps a missing entry from holding up the
# caller for long.
FINAL_ENTRY_TIMEOUT_S = 0.5
FINAL_ENTRY_POLL_INTERVAL_S = 0.02


async def wait_for_final_transcript_entry(
    tracker: "TurnLifecycle",
    session: SessionState,
    *,
    timeout: float = FINAL_ENTRY_TIMEOUT_S,
    poll_interval: float = FINAL_ENTRY_POLL_INTERVAL_S,
) -> bool:
    """Wait until the last main agent turn's final transcript entry is on disk.

    The final reply's streamed ``AssistantMessage`` carries no usage, so the
    transcript is the only source of that LLM run's tokens. When the reply is
    a single text entry, the CLI writes it at about the same moment it sends
    ``ResultMessage``, and an immediate reconcile can miss it and leave the run
    with no ``usage_metadata``.

    Polls the main transcript for the entry with a ``stop_reason`` for the
    last main agent ``message_id``, for at most *timeout* seconds. Returns
    whether the entry was found. Returns ``False`` at once when there is no
    transcript path, no main agent turn, or no transcript file.
    """
    path = session.main_transcript_path
    last_run = tracker.last_main_run
    outputs = getattr(last_run, "outputs", None)
    message_id = outputs.get("id") if isinstance(outputs, dict) else None
    if not path or not message_id or not os.path.exists(path):
        return False

    loop = asyncio.get_running_loop()
    deadline = loop.time() + timeout
    while True:
        _usage, stop_reasons = read_usage_and_stop_reasons_from_transcript(path)
        if message_id in stop_reasons:
            return True
        remaining = deadline - loop.time()
        if remaining <= 0:
            logger.debug(f"Final transcript entry for {message_id} not written within {timeout}s")
            return False
        await asyncio.sleep(min(poll_interval, remaining))


def reconcile_from_transcripts(
    tracker: "TurnLifecycle",
    session: Optional[SessionState] = None,
) -> None:
    """Read transcripts and reconcile LLM runs.

    This function does two things after the conversation ends:

    1. **Missing subagent LLM runs** — creates LLM runs for subagent
       turns whose ``message_id`` is not already in
       ``tracker.llm_runs_by_message_id``.

    2. **Usage and stop reason correction** — patches accurate usage and
       the Anthropic ``stop_reason`` from the JSONL transcripts onto all
       LLM runs (both streamed and synthetic).

    If *session* is omitted the current ContextVar-bound session (or the
    module-level default) is used. The caller in ``receive_response``
    passes the per-conversation session explicitly to stay safe under
    concurrent tracing.
    """
    if session is None:
        session = _current_session_or_default()
    _create_missing_subagent_llm_runs(tracker, session)
    _patch_llm_runs_from_transcripts(tracker, session)


# ── Step 1: synthetic subagent LLM runs ─────────────────────────────


def _create_missing_subagent_llm_runs(
    tracker: "TurnLifecycle",
    session: SessionState,
) -> None:
    # Guard against the same message_id being processed twice (e.g. if
    # the same transcript path appears multiple times in the list).
    created: set[str] = set()
    for path, subagent_run in session.subagent_transcript_paths:
        try:
            turns = read_llm_turns_from_transcript(path)
            for turn in turns:
                mid = turn["message_id"]
                if mid in tracker.llm_runs_by_message_id:
                    continue
                if mid in created:
                    continue

                ts = _parse_timestamp(turn.get("timestamp"))

                input_messages = turn.get("input_messages", [])
                llm_metadata: dict[str, Any] = {
                    "ls_provider": "anthropic",
                }
                if turn.get("model"):
                    llm_metadata["ls_model_name"] = turn["model"]

                llm_run = subagent_run.create_child(
                    name=LLM_RUN_NAME,
                    run_type="llm",
                    inputs={"messages": input_messages} if input_messages else {},
                    extra={"metadata": llm_metadata},
                    start_time=ts,
                )

                llm_run.outputs = {
                    "content": turn.get("content", []),
                    "role": "assistant",
                    "id": mid,
                    "stop_reason": turn["stop_reason"],
                }

                raw_usage = turn.get("usage")
                if raw_usage:
                    usage_meta = extract_usage_metadata(raw_usage)
                    if usage_meta:
                        meta = llm_run.extra.setdefault("metadata", {})
                        meta["usage_metadata"] = usage_meta

                llm_run.end(end_time=ts)
                try:
                    llm_run.post()
                    llm_run.patch()
                except Exception as e:
                    logger.warning(f"Failed to post/patch subagent LLM run: {e}")

                tracker.llm_runs_by_message_id[mid] = llm_run
                created.add(mid)
                logger.debug(f"Created missing subagent LLM run for message {mid}")
        except Exception as e:
            logger.warning(
                f"Failed to create subagent LLM runs from {path}: {e}",
                exc_info=True,
            )


# ── Step 2: usage and stop reason patching ──────────────────────────


def _patch_llm_runs_from_transcripts(
    tracker: "TurnLifecycle",
    session: SessionState,
) -> None:
    """Patch usage metadata and ``stop_reason`` onto LLM runs.

    Both come from the same assistant entries, so each transcript is read
    once.  The live stream relays ``stop_reason: null``, making this the only
    source for every turn but the last — the last is covered by
    ``ResultMessage``, whose transcript entry is usually not on disk yet.

    Runs created by :func:`_create_missing_subagent_llm_runs` are already
    complete and already patched, so only changed values are written — that
    keeps the counts below honest about what actually reached the server.
    """
    if not tracker.llm_runs_by_message_id:
        return

    # Main first, so a subagent transcript wins on the (unexpected) overlap.
    paths = [path for path, _run in session.subagent_transcript_paths]
    if session.main_transcript_path:
        paths.insert(0, session.main_transcript_path)

    all_usage: dict[str, dict[str, Any]] = {}
    all_stop_reasons: dict[str, str] = {}
    for path in paths:
        usage, stop_reasons = read_usage_and_stop_reasons_from_transcript(path)
        all_usage.update(usage)
        all_stop_reasons.update(stop_reasons)

    patched_usage = patched_stop = 0
    for message_id, run in tracker.llm_runs_by_message_id.items():
        meta = run.extra.setdefault("metadata", {})
        run_usage = all_usage.get(message_id)
        if run_usage and meta.get("usage_metadata") != run_usage:
            meta["usage_metadata"] = run_usage
            patched_usage += 1

        # Writes into a throwaway dict if outputs is somehow not one, rather
        # than raising: this runs in receive_response's finally block.
        outputs = run.outputs if isinstance(run.outputs, dict) else {}
        run_stop_reason = all_stop_reasons.get(message_id)
        if run_stop_reason and outputs.get("stop_reason") != run_stop_reason:
            outputs["stop_reason"] = run_stop_reason
            patched_stop += 1

    if patched_usage or patched_stop:
        logger.debug(f"Patched {patched_usage} usage and {patched_stop} stop reason(s) onto LLM runs from transcripts")


# ── Helpers ─────────────────────────────────────────────────────────


def _parse_timestamp(value: Optional[str]) -> Optional[datetime]:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (ValueError, TypeError):
        return None
