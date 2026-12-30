# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union
from typing_extensions import Required, Annotated, TypedDict

from ..._types import SequenceNotStr, Base64FileInput
from ..._utils import PropertyInfo

__all__ = ["CommandCreateParams", "OnExit", "RunConfig"]


class CommandCreateParams(TypedDict, total=False):
    command: Required[Union[str, SequenceNotStr[str]]]
    """Command accepts either a shell command string or an argv string array."""

    command_id: str
    """CommandID optionally sets a client-chosen command identifier.

    Passing an already-running or recently finished command_id returns that command
    without starting a second process. A UUIDv7 is generated when omitted.
    """

    keep_alive: bool
    """KeepAlive prevents the sandbox from idle-stopping while this command is running.

    Defaults to false (opt-in) and requires timeout_seconds between 1 and 86400 (24
    hours) so a hung command cannot keep a sandbox awake indefinitely.
    """

    on_exit: OnExit
    """
    OnExit configures an HTTPS webhook notified when this command exits or when the
    sandbox stops before an exit code is observed.
    """

    run_config: RunConfig
    """
    RunConfig overrides user, working directory, and environment variables for this
    command only.
    """

    shell: str
    """Shell overrides the default shell when command is a shell string."""

    stdin: Annotated[Union[str, Base64FileInput], PropertyInfo(format="base64")]
    """
    Stdin is written to the process as it spawns (base64-encoded on the wire), after
    which stdin is closed.
    """

    timeout_seconds: int
    """TimeoutSeconds bounds wall-clock execution time in seconds (0 means no timeout).

    Required (1-86400 seconds) when keep_alive is true.
    """


class OnExit(TypedDict, total=False):
    """
    OnExit configures an HTTPS webhook notified when this command exits or
    when the sandbox stops before an exit code is observed.
    """

    url: Required[str]
    """URL is the HTTPS endpoint receiving the signed exit notification POST."""

    headers: Dict[str, str]
    """
    Headers are optional static HTTP headers sent on the webhook request. Reserved
    headers (Content-Type, Host, Content-Length, Transfer-Encoding, and
    X-LangSmith-Signature-JWT) are rejected.
    """

    metadata: Dict[str, object]
    """
    Metadata is an optional JSON object echoed back in the webhook payload for
    caller correlation (at most 4 KiB JSON-encoded).
    """


class RunConfig(TypedDict, total=False):
    """
    RunConfig overrides user, working directory, and environment variables
    for this command only.
    """

    env_vars: Dict[str, str]

    user: str

    work_dir: str
