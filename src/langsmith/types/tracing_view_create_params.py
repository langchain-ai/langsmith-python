# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["TracingViewCreateParams"]


class TracingViewCreateParams(TypedDict, total=False):
    compiled: Required[str]
    """CommonJS JavaScript produced by the custom view compiler."""

    name: Required[str]
    """Display name for the view."""

    source: Required[str]
    """Editable JSX or TSX component source."""

    agent_id: str
    """Owning agent ID. Omit to create a workspace view."""

    runtime_version: int
    """Sandbox runtime version.

    Use 1 for Preact or 2 for React with Macaw. Defaults to 1.
    """
