# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["CommitCreateParams"]


class CommitCreateParams(TypedDict, total=False):
    owner: Required[str]

    manifest: Required[object]
    """
    Manifest is the serialized prompt object (LangChain JSON) to store as the new
    commit. A manifest identical to the latest commit is rejected with 409.
    """

    description: str
    """Description is an optional human-readable note stored with the commit."""

    parent_commit: str
    """ParentCommit is the hash (8 to 64 characters) of the repository's latest commit.

    Omit it only for the first commit; any other value is rejected with 409.
    """

    skip_webhooks: object
    """SkipWebhooks allows skipping webhook notifications.

    Can be true (boolean) to skip all, or an array of webhook UUIDs to skip specific
    ones.
    """
