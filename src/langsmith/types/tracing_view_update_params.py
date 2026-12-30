# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["TracingViewUpdateParams"]


class TracingViewUpdateParams(TypedDict, total=False):
    compiled: str
    """CommonJS JavaScript produced by the custom view compiler."""

    name: str
    """Display name for the view."""

    runtime_version: int
    """Sandbox runtime version.

    Use 1 for Preact or 2 for React with Macaw. Send compiled JavaScript when
    changing the runtime.
    """

    source: str
    """Editable JSX or TSX component source."""
