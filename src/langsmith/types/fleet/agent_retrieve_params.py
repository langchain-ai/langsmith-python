# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["AgentRetrieveParams"]


class AgentRetrieveParams(TypedDict, total=False):
    include: Literal["owner", "files"]
    """
    Comma-separated relations to hydrate: `owner` (resolve `owner_id` into an
    `owner` object) and/or `files` (raw file map). Omitted by default. The legacy
    `include_files=true` boolean is a deprecated alias for `include=files`.
    """
