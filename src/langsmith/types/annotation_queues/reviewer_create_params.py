# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["ReviewerCreateParams"]


class ReviewerCreateParams(TypedDict, total=False):
    identity_id: Required[str]
    """
    Identity ID of the workspace member to add: the id in a queue's
    assigned_reviewers, not a user ID.
    """

    should_redistribute: bool
    """Give the new reviewer pending reviews nobody has opened.

    Defaults to true. Only applies when the queue's reviews per item is a number.
    """
