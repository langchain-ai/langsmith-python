# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["FileEntryParam"]


class FileEntryParam(TypedDict, total=False):
    content: Required[str]

    type: Required[Literal["file"]]

    encoding: Literal["utf-8", "base64"]
    """
    base64 when content is base64-encoded bytes that are not UTF-8 text; omitted or
    utf-8 for text.
    """
