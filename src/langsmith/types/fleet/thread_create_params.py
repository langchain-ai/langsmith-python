# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict
from typing_extensions import Literal, TypedDict

__all__ = ["ThreadCreateParams", "Options"]


class ThreadCreateParams(TypedDict, total=False):
    agent_id: str

    if_exists: Literal["do_nothing", "raise"]
    """
    How to handle a thread_id that already exists: "raise" returns an error,
    "do_nothing" returns the existing thread.
    """

    metadata: Dict[str, object]

    options: Options

    thread_id: str


class Options(TypedDict, total=False):
    should_provision_sandbox: bool
    """ShouldProvisionSandbox overrides whether to provision a sandbox.

    When omitted, provisioning follows the assistant configuration.
    """

    test_run: bool
    """TestRun marks the thread as a test run; filtered out of usage and analytics."""
