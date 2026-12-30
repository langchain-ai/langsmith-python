"""Shared fixtures for the sandbox unit tests."""

from __future__ import annotations

from pathlib import Path

import pytest

from langsmith import utils as ls_utils


@pytest.fixture(autouse=True)
def _no_real_profile(monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    """Keep the developer's own ``langsmith auth login`` profile out of the tests."""
    monkeypatch.setenv("LANGSMITH_CONFIG_FILE", str(tmp_path / "no-langsmith-config.json"))
    monkeypatch.delenv("LANGSMITH_PROFILE", raising=False)
    ls_utils.get_env_var.cache_clear()
    yield
    ls_utils.get_env_var.cache_clear()


@pytest.fixture(autouse=True)
def _no_background_tracing(monkeypatch: pytest.MonkeyPatch):
    """Keep the wrapped ``langsmith.Client`` off the network.

    Its tracing thread fetches ``/info`` when it starts, which the sandbox tests neither mock nor need.
    """
    monkeypatch.setattr("langsmith.client._tracing_control_thread_func", lambda client_ref: None)
