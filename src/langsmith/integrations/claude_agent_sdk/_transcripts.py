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

from ._config import get_tracing_config
from ._hooks import SessionState, _current_session_or_default
from ._usage import (
    extract_usage_metadata,
    read_hook_outputs_from_transcript,
    ScanStart,
    read_new_tool_hooks,
    scan_hook_outputs,
    read_llm_turns_from_transcript,
    read_usage_and_stop_reasons_from_transcript,
)

if TYPE_CHECKING:
    from ._client import TurnLifecycle

logger = logging.getLogger(__name__)

LLM_RUN_NAME = "claude.assistant.turn"

# Hook events tied to one tool call, and the side of its run they go on.
# Every other event goes in the outputs of the root run.
_TOOL_HOOK_FIELDS = {
    "PreToolUse": "inputs",
    "PermissionRequest": "inputs",
    "Elicitation": "inputs",
    "ElicitationResult": "inputs",
    "PostToolUse": "outputs",
    "PostToolUseFailure": "outputs",
    "PermissionDenied": "outputs",
}

# Root run: these fire once the prompt is being handled or after it, so they go
# in the outputs. Any other hook (`UserPromptSubmit`, `SessionStart`, ...) is
# context given before the response and goes in the inputs.
_ROOT_OUTPUT_HOOKS = frozenset(
    {
        "PostToolBatch",
        "Notification",
        "MessageDisplay",
        "SubagentStop",
        "TaskCompleted",
        "Stop",
        "StopFailure",
        "TeammateIdle",
        "ConfigChange",
        "CwdChanged",
        "DirectoryAdded",
        "FileChanged",
        "WorktreeRemove",
        "PostCompact",
        "SessionEnd",
    }
)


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

    This function does three things after the conversation ends:

    1. **Missing subagent LLM runs** — creates LLM runs for subagent
       turns whose ``message_id`` is not already in
       ``tracker.llm_runs_by_message_id``.

    2. **Usage and stop reason correction** — patches accurate usage and
       the Anthropic ``stop_reason`` from the JSONL transcripts onto all
       LLM runs (both streamed and synthetic).

    3. **Hook outputs** — with ``capture_hook_outputs``, adds the text hooks
       gave Claude to the tool and root runs, then patches the tool runs
       still held for it.

    If *session* is omitted the current ContextVar-bound session (or the
    module-level default) is used. The caller in ``receive_response``
    passes the per-conversation session explicitly to stay safe under
    concurrent tracing.
    """
    if session is None:
        session = _current_session_or_default()
    try:
        _create_missing_subagent_llm_runs(tracker, session)
        _patch_llm_runs_from_transcripts(tracker, session)
    finally:
        # Held tool runs must be patched whatever happens above.
        _attach_hook_outputs(session)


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


# ── Step 3: hook outputs ────────────────────────────────────────────


def release_held_tool_runs(session: SessionState) -> None:
    """Patch the main agent's held tool runs when its next turn starts.

    A tool's hooks have run by then and the CLI has saved their text. Tool
    runs of a subagent wait for the end of the response: its transcript path
    is only known once it stops.
    """
    root_run = session.root_run
    if not session.held_tool_runs or root_run is None or not session.main_transcript_path:
        return
    ready = {i: run for i, run in session.held_tool_runs.items() if run.parent_run_id == root_run.id}
    if not ready:
        return
    try:
        # Only the lines added since the last turn: a long response is not
        # read again from its start at every turn.
        path = session.main_transcript_path
        scanned = session.tool_hook_scan
        new_hooks, offset = read_new_tool_hooks(path, scanned[1] if scanned and scanned[0] == path else 0)
        session.tool_hook_scan = (path, offset)
        # Other hooks carry an id too; they belong to the end-of-response read.
        session.pending_tool_hooks += [h for h in new_hooks if h["name"] in _TOOL_HOOK_FIELDS]
    except Exception as e:
        logger.warning(f"Failed to read hook outputs: {e}", exc_info=True)
    # The CLI can save a tool's hooks a moment after the next turn starts. A
    # run with no output hook read yet waits one more turn, once.
    saved = {h["tool_use_id"] for h in session.pending_tool_hooks if _TOOL_HOOK_FIELDS[h["name"]] == "outputs"}
    waiting = ready.keys() - saved - session.deferred_tool_runs
    session.deferred_tool_runs |= waiting
    ready = {i: run for i, run in ready.items() if i not in waiting}
    hooks = [h for h in session.pending_tool_hooks if h["tool_use_id"] in ready]
    # ponytail: hooks of tool calls this session never releases are kept;
    # the cap bounds them, key them by response if that ever drops a live one.
    session.pending_tool_hooks = [h for h in session.pending_tool_hooks if h["tool_use_id"] not in ready][-500:]
    _, taken = _patch_with_hooks(ready, hooks)
    for tool_use_id in ready:
        del session.held_tool_runs[tool_use_id]
        session.released_tool_hooks[tool_use_id] = taken.get(tool_use_id, 0)


def _attach_hook_outputs(session: SessionState) -> None:
    """Add hook outputs to the tool and root runs, then patch held tool runs.

    A hook tied to a tool call goes on that tool run; any other hook, or one
    whose tool run is not held, goes on the root run.
    """
    hooks: list[dict[str, Any]] = []
    try:
        if get_tracing_config().get("capture_hook_outputs"):
            main_path = session.main_transcript_path or session.prompt_transcript_path
            if main_path:
                main_hooks, resume_at = scan_hook_outputs(
                    main_path,
                    last_prompt_only=True,
                    message_ids=session.response_message_ids,
                    start=_hook_scan_start(session, main_path),
                )
                hooks += main_hooks
                # Moved only here, once the response is over: the next one
                # starts at this prompt or later.
                if resume_at is not None:
                    session.hook_scan_start = (main_path, resume_at)
            for path, _run in session.subagent_transcript_paths:
                # A subagent resumed in a later response appends to the same
                # file: only what was added since the last read is new.
                subagent_hooks = read_hook_outputs_from_transcript(path)
                hooks += subagent_hooks[session.subagent_hooks_read.get(path, 0) :]
                session.subagent_hooks_read[path] = len(subagent_hooks)
            hooks = [h for h in hooks if not _already_released(session, h)]
    except Exception as e:
        logger.warning(f"Failed to read hook outputs: {e}", exc_info=True)
        hooks = []

    # Held tool runs must be patched whatever happened above.
    root_hooks, _ = _patch_with_hooks(session.held_tool_runs, hooks)
    # The read above placed these tools' hooks; the turn-by-turn read is done with them.
    done = session.held_tool_runs.keys() | session.released_tool_hooks.keys()
    session.pending_tool_hooks = [h for h in session.pending_tool_hooks if h["tool_use_id"] not in done]
    session.held_tool_runs.clear()
    session.released_tool_hooks.clear()

    root_run = session.root_run
    if root_run is not None:
        for hook in root_hooks:
            entry = {"name": hook["name"], "output": hook["output"]}
            side = _TOOL_HOOK_FIELDS.get(hook["name"]) or (
                "outputs" if hook["name"] in _ROOT_OUTPUT_HOOKS else "inputs"
            )
            if side == "inputs":
                root_run.inputs = _with_hook(root_run.inputs, entry)
                # `trace()` patches the root run; make that patch carry the inputs.
                root_run._patch_inputs = True
            else:
                root_run.outputs = _with_hook(root_run.outputs, entry)


def _hook_scan_start(session: SessionState, path: str) -> Optional[ScanStart]:
    """Where to start reading *path* for hook outputs, if a previous read left a mark for it."""
    saved = session.hook_scan_start
    return saved[1] if saved and saved[0] == path else None


def _already_released(session: SessionState, hook: dict[str, Any]) -> bool:
    """Whether :func:`release_held_tool_runs` already put this hook on its tool run."""
    remaining = session.released_tool_hooks.get(hook["tool_use_id"], 0)
    if hook["name"] not in _TOOL_HOOK_FIELDS or not remaining:
        return False
    session.released_tool_hooks[hook["tool_use_id"]] = remaining - 1
    return True


def _patch_with_hooks(
    tool_runs: dict[str, Any], hooks: list[dict[str, Any]]
) -> tuple[list[dict[str, Any]], dict[str, int]]:
    """Add each tool hook to its run in ``tool_runs``, then patch every run.

    Returns the hooks that found no tool run, and how many each run took.
    """
    leftover: list[dict[str, Any]] = []
    taken: dict[str, int] = {}
    with_input_hooks: set[str] = set()
    try:
        for hook in hooks:
            tool_use_id = hook["tool_use_id"]
            side = _TOOL_HOOK_FIELDS.get(hook["name"])
            tool_run = tool_runs.get(tool_use_id) if side else None
            if tool_run is None:
                leftover.append(hook)
                continue
            entry = {"name": hook["name"], "output": hook["output"]}
            if side == "inputs":
                tool_run.inputs = _with_hook(tool_run.inputs, entry)
                with_input_hooks.add(tool_use_id)
            else:
                tool_run.outputs = _with_hook(tool_run.outputs, entry)
            taken[tool_use_id] = taken.get(tool_use_id, 0) + 1
    except Exception as e:
        logger.warning(f"Failed to attach hook outputs: {e}", exc_info=True)
    finally:
        for tool_use_id, tool_run in tool_runs.items():
            try:
                # Inputs are left out of a patch by default; send them when a
                # hook was added there.
                tool_run.patch(exclude_inputs=False if tool_use_id in with_input_hooks else None)
            except Exception as e:
                logger.warning(f"Failed to patch tool run {tool_use_id}: {e}")
    return leftover, taken


def _with_hook(payload: Optional[dict[str, Any]], entry: dict[str, str]) -> dict[str, Any]:
    """Return a copy of *payload* with *entry* appended to its ``hooks`` list.

    A copy, because run payloads can be the SDK's own message dicts.
    """
    payload = payload if isinstance(payload, dict) else {}
    existing = payload.get("hooks")
    return {**payload, "hooks": [*(existing if isinstance(existing, list) else []), entry]}


# ── Helpers ─────────────────────────────────────────────────────────


def _parse_timestamp(value: Optional[str]) -> Optional[datetime]:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (ValueError, TypeError):
        return None
