"""Deprecation of the separate sandbox clients in favour of the main client's ``sandboxes``."""

from __future__ import annotations

import warnings

from langsmith._internal._beta_decorator import LangSmithDeprecationWarning, _suppress_deprecation

_warned: set[str] = set()


def warn_sandbox_client_deprecated(name: str, replacement: str) -> None:
    """Warn, once per process for each class, that a separate sandbox client is deprecated."""
    if name in _warned or _suppress_deprecation.get():
        return
    _warned.add(name)
    warnings.warn(
        f"langsmith.sandbox.{name} is deprecated and will be removed in a future major release. "
        f"Use {replacement} instead: it has the same methods and works through the main LangSmith client. "
        "client.sandboxes is async on langsmith.Client and langsmith.AsyncClient alike.",
        LangSmithDeprecationWarning,
        stacklevel=3,
    )
