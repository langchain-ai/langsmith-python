"""Run repository-aware Throng plans as LangSmith evaluation targets."""

import json
import os
import signal
import subprocess
from collections.abc import Callable
from pathlib import Path
from typing import Any

from langsmith import run_helpers as rh

_RELEASE = "aqua:Mattbusel/throng@0.5.20"


def _execute(args: list[str], root: Path, timeout: float, prompt: str | None = None) -> str:
    with subprocess.Popen(
        args,
        cwd=root,
        stdin=subprocess.PIPE if prompt is not None else subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        encoding="utf-8",
        start_new_session=os.name == "posix",
    ) as process:
        try:
            stdout, _ = process.communicate(prompt, timeout=timeout)
        except BaseException:
            # Tools can outlive the CLI and hold the output pipe open.
            try:
                if os.name == "posix":
                    os.killpg(process.pid, signal.SIGKILL)
                else:
                    process.kill()
            except ProcessLookupError:
                pass
            raise
        if process.returncode:
            raise subprocess.CalledProcessError(process.returncode, args)
        return stdout


def create_throng_target(
    repository: str | Path, *, install: bool = False, timeout: float = 300
) -> Callable[[dict[str, Any]], dict[str, str]]:
    """Create a target for datasets with a string ``prompt`` input.

    Example:
        from langsmith import Client
        from langsmith.integrations.throng import create_throng_target

        target = create_throng_target("/trusted/project", install=True)
        Client().evaluate(target, data="migration-plans", max_concurrency=1)

    The target runs the installed Throng CLI in plan mode. Setting
    ``install=True`` explicitly allows mise to fetch the pinned GitHub release
    when the target runs. Use trusted inputs and an isolated, trusted checkout.
    Throng can retain session data, run tools and send repository context to
    the configured model provider, which can incur charges. Plan mode is not
    an OS sandbox. LangSmith tracing records prompts, plans and usage totals.
    Timeout applies per command. On POSIX it terminates the process group,
    while on Windows it terminates only the direct child.
    """
    root = Path(repository).resolve(strict=True)
    if not root.is_dir() or timeout <= 0:
        raise ValueError("Expected a repository directory and positive timeout")

    @rh.traceable(name="Throng plan", run_type="chain", process_inputs=lambda args: args["inputs"])
    def plan(inputs: dict[str, Any]) -> dict[str, str]:
        prompt = inputs.get("prompt")
        if not isinstance(prompt, str) or not prompt.strip():
            raise ValueError("Expected a non-empty prompt string")
        if any((root / p).exists() for p in (".mcp.json", ".throng/config.toml", ".throng/mcp.json")):
            raise ValueError("Use a checkout without repository Throng or MCP configuration")
        binary = "throng"
        try:
            if install:
                # Launch the executable directly so timeout targets the agent.
                for args in (["install", _RELEASE], ["which", "--tool", _RELEASE, "throng"]):
                    binary = _execute(["mise", "--no-config", *args], root, timeout).strip()
                if not Path(binary).is_absolute():
                    raise RuntimeError("Could not resolve the installed Throng executable")
            result = _execute([binary, "--repo", ".", "--mode", "plan", "--json", "-p", "-"], root, timeout, prompt)
        except (OSError, subprocess.SubprocessError, UnicodeError):
            raise RuntimeError("Throng failed. Check the CLI installation, model and timeout.") from None
        # Earlier lines include tool events and context that should not become
        # evaluation output. Never fall back to a partial answer.
        try:
            final = json.loads(result.rstrip().splitlines()[-1])
            outcome = final["outcome"]
            text = outcome["text"]
            if (
                final["type"] != "result"
                or final["exit_code"] != 0
                or outcome.get("stopped")
                or not isinstance(text, str)
                or not text.strip()
            ):
                raise ValueError
        except (IndexError, KeyError, TypeError, ValueError):
            raise RuntimeError("Throng returned no complete plan") from None

        run = rh.get_current_run_tree()
        cost = final.get("cost")
        totals = cost.get("total") if isinstance(cost, dict) else None
        if run is not None and isinstance(totals, dict):
            run.add_metadata(
                {
                    f"throng_{key}": totals[key]
                    for key in ("input_tokens", "output_tokens", "calls")
                    if isinstance(totals.get(key), int)
                }
            )
        return {"plan": text}

    return plan
