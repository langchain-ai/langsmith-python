# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union
from typing_extensions import Literal, Required, TypedDict

from ..._types import SequenceNotStr

__all__ = ["SnapshotCreateParams", "RunConfig"]


class SnapshotCreateParams(TypedDict, total=False):
    docker_image: Required[str]

    fs_capacity_bytes: Required[int]

    name: Required[str]

    architecture: Literal["amd64", "arm64"]
    """
    Architecture is the CPU architecture to build the snapshot for: amd64 (x86-64)
    or arm64. The image must have a build for it, and sandboxes created from the
    snapshot run on it. Omitted, the snapshot is built for the deployment's default
    architecture. A deployment with no hosts of the architecture rejects the
    request.
    """

    description: str
    """
    Description says what this snapshot's image can do, so a caller can hand it to
    an agent as a capability summary. At most 1024 characters.
    """

    labels: Dict[str, str]
    """
    Labels seed the snapshot's labels, overriding any label of the same key derived
    from the Docker image.
    """

    nested_virtualization: bool
    """
    NestedVirtualization, when true, makes sandboxes created from this snapshot ask
    to run virtual machines of their own, unless their create request says
    otherwise. Default false.
    """

    registry_id: str

    run_config: RunConfig
    """
    RunConfig overrides the runtime configuration taken from the Docker image. Every
    sandbox created from the snapshot runs as the image's USER, in its WORKDIR, with
    its ENV beneath the sandbox's own env_vars; user and work_dir given here replace
    the image's, and env_vars merge over it.
    """

    startup_command: Union[str, SequenceNotStr[str]]
    """
    StartupCommand is what sandboxes created from the snapshot keep running in the
    background, unless their create request sets their own. A string runs through
    the sandbox's shell; an array is an argv. Unlike a Docker image's CMD, it runs
    in the background alongside the sandbox rather than as its main process. Anyone
    who can read the snapshot sees it, so pass credentials in run_config.env_vars,
    not on its command line.
    """

    tag: str
    """mutable Docker-style tag; defaults to "latest" """


class RunConfig(TypedDict, total=False):
    """
    RunConfig overrides the runtime configuration taken from the Docker image.
    Every sandbox created from the snapshot runs as the image's USER, in its
    WORKDIR, with its ENV beneath the sandbox's own env_vars; user and
    work_dir given here replace the image's, and env_vars merge over it.
    """

    env_vars: Dict[str, str]

    user: str

    work_dir: str
