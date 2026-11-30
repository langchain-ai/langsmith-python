# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["FileEntry"]


class FileEntry(BaseModel):
    content: str

    type: Literal["file"]

    encoding: Optional[Literal["utf-8", "base64"]] = None
    """
    base64 when content is base64-encoded bytes that are not UTF-8 text; omitted or
    utf-8 for text.
    """
