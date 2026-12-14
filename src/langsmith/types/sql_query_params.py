# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .._types import SequenceNotStr

__all__ = ["SqlQueryParams"]


class SqlQueryParams(TypedDict, total=False):
    project_ids: Required[SequenceNotStr[str]]
    """ProjectIDs are the tracing projects the query can read."""

    query: Required[str]
    """Query is a single read-only SQL statement in PostgreSQL-style syntax.

    Queries over runs need a `start_time` lower bound. Read JSON fields such as
    metadata with `->` and `->>`, e.g. `metadata->>'key'`; `->>` also reads JSON
    stored as text, e.g. `(outputs->>'content')->>'status'`. Count conditionally
    with `count(*) FILTER (WHERE ...)`. inputs, outputs and error can be selected
    but not used in conditions; match text in them with `SEARCH(column, 'text')` in
    `WHERE`.
    """

    schema_only: bool
    """Return the query's column names and types with zero result rows."""
