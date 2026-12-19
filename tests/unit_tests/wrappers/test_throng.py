import json
import os
import signal
import subprocess
from unittest.mock import MagicMock, Mock

import pytest

from langsmith.integrations import throng
from langsmith.integrations.throng import create_throng_target
from langsmith import run_helpers as rh
from langsmith.evaluation._runner import _ensure_traceable


@pytest.mark.parametrize("install", [False, True])
def test_evaluation_target(tmp_path, monkeypatch, install):
    result = {
        "type": "result",
        "exit_code": 0,
        "outcome": {"text": "Review parser", "stopped": None},
        "cost": {"total": {"input_tokens": 2, "output_tokens": 6, "calls": 1, "private": 42}},
    }
    launch = Mock(return_value='{"type":"session.turn","text":"private"}\n' + json.dumps(result))
    binary = str(tmp_path / "throng") if install else "throng"
    if install:
        launch.side_effect = ["", binary, launch.return_value]
    monkeypatch.setattr(throng, "_execute", launch)
    runs = []
    target = create_throng_target(tmp_path, install=install)
    assert _ensure_traceable(target) is target
    assert not launch.called
    prompt = "--yes\n$(echo unsafe)"
    with rh.tracing_context(enabled="local"):
        assert target({"prompt": prompt}, langsmith_extra={"on_end": runs.append}) == {"plan": "Review parser"}
    if install:
        assert launch.call_args_list[0].args[0] == ["mise", "--no-config", "install", "aqua:Mattbusel/throng@0.5.20"]
        assert launch.call_args_list[1].args[0] == [
            "mise",
            "--no-config",
            "which",
            "--tool",
            "aqua:Mattbusel/throng@0.5.20",
            "throng",
        ]
    assert launch.call_args.args[0] == [binary, "--repo", ".", "--mode", "plan", "--json", "-p", "-"]
    assert launch.call_args.args[3] == prompt
    assert launch.call_args.args[1] == tmp_path.resolve()
    assert runs[0].inputs == {"prompt": prompt}
    assert runs[0].metadata["throng_input_tokens"] == 2
    assert runs[0].metadata["throng_output_tokens"] == 6
    assert "throng_private" not in runs[0].metadata


@pytest.mark.parametrize(
    "output", ["", "{", '{"type":"result","exit_code":0,"outcome":{"text":"partial","stopped":"budget"}}']
)
def test_incomplete(tmp_path, monkeypatch, output):
    monkeypatch.setattr(throng, "_execute", Mock(return_value=output))
    with pytest.raises(RuntimeError, match="complete plan"):
        create_throng_target(tmp_path)({"prompt": "Review parser"})


def test_reject_overrides_before_launch(tmp_path, monkeypatch):
    launch = Mock()
    monkeypatch.setattr(throng, "_execute", launch)
    target = create_throng_target(tmp_path)
    with pytest.raises(ValueError, match="prompt"):
        target({"prompt": " "})
    (tmp_path / ".mcp.json").write_text("{}")
    with pytest.raises(ValueError, match="MCP"):
        target({"prompt": "test"})
    launch.assert_not_called()


def test_process_failure(tmp_path, monkeypatch):
    launch = MagicMock()
    process = launch.return_value.__enter__.return_value
    process.communicate.side_effect = subprocess.TimeoutExpired("private", 1)
    monkeypatch.setattr(subprocess, "Popen", launch)
    killpg = Mock()
    monkeypatch.setattr(os, "killpg", killpg, raising=False)
    with pytest.raises(RuntimeError, match="Throng failed") as exc:
        create_throng_target(tmp_path)({"prompt": "test"})
    assert "private" not in str(exc.value)
    process.communicate.assert_called_once_with("test", timeout=300)
    if os.name == "posix":
        assert launch.call_args.kwargs["start_new_session"]
        killpg.assert_called_once_with(process.pid, signal.SIGKILL)
    else:
        process.kill.assert_called_once_with()
