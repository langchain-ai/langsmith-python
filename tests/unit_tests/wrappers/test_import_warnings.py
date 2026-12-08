"""Import-time warnings of the `langsmith.wrappers` package.

Each case runs in a fresh interpreter, so pytest's filters and already-imported modules don't apply.
"""

import os
import subprocess
import sys

# Only the shim's own warning becomes an error, whatever else a Python version deprecates.
_SHIM_WARNING_AS_ERROR = ["-W", "error:langsmith.wrappers._openai_agents is deprecated:DeprecationWarning"]


def _import(statement: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, *_SHIM_WARNING_AS_ERROR, "-c", statement],
        env={k: v for k, v in os.environ.items() if k not in ("PYTHONWARNINGS", "PYTHONDEVMODE")},
        capture_output=True,
        text=True,
    )


def test_public_wrappers_import_does_not_warn() -> None:
    result = _import("from langsmith.wrappers import OpenAIAgentsTracingProcessor, wrap_anthropic, wrap_openai")
    assert result.returncode == 0, result.stderr


def test_moved_openai_agents_module_still_warns() -> None:
    result = _import("import langsmith.wrappers._openai_agents")
    assert result.returncode != 0
    assert "langsmith.integrations.openai_agents_sdk" in result.stderr
