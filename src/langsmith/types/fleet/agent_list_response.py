# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = [
    "AgentListResponse",
    "Backend",
    "BackendComputerEnvironment",
    "BackendSandboxConfig",
    "Display",
    "Model",
    "Options",
    "Owner",
    "Permissions",
    "PermissionsSharedUsers",
    "Tracing",
]


class BackendComputerEnvironment(BaseModel):
    """Only for computer_environment.

    Omit on create to inherit the workspace default.
    On PATCH, null inherits the default and omitting it keeps the selection.
    Reads omit it when inheriting the workspace default.
    """

    id: str


class BackendSandboxConfig(BaseModel):
    """Required for both computer backends; computer_environment accepts only scope."""

    delete_after_stop_seconds: Optional[int] = None
    """Time after a sandbox is stopped before it is deleted, in seconds.

    Omit it to use the platform default. Set it to 0 to disable automatic deletion.
    """

    idle_ttl_seconds: Optional[int] = None
    """Idle timeout after which an unused sandbox is paused, in seconds."""

    policy_ids: Optional[List[str]] = None
    """Sandbox policies governing tool execution."""

    sandbox_id: Optional[str] = None
    """Pinned sandbox instance the agent reuses across runs.

    When omitted for an agent-scoped sandbox, the server provisions one before
    returning the agent.
    """

    sandbox_slug: Optional[str] = None
    """Server-generated slug used to address a provisioned agent-scoped sandbox."""

    scope: Optional[Literal["thread", "agent"]] = None
    """
    Required for sandbox and computer_environment: thread isolates each thread;
    agent shares one computer across threads.
    """

    snapshot_id: Optional[str] = None
    """Snapshot used when creating new sandbox-backed computers."""

    status: Optional[str] = None
    """Current state of a server-provisioned agent-scoped sandbox."""


class Backend(BaseModel):
    computer_environment: Optional[BackendComputerEnvironment] = None
    """Only for computer_environment.

    Omit on create to inherit the workspace default. On PATCH, null inherits the
    default and omitting it keeps the selection. Reads omit it when inheriting the
    workspace default.
    """

    sandbox_config: Optional[BackendSandboxConfig] = None
    """Required for both computer backends; computer_environment accepts only scope."""

    type: Optional[Literal["state", "sandbox", "computer_environment"]] = None
    """Defaults to state: no computer, files scoped to a thread.

    sandbox uses an isolated computer; computer_environment uses a workspace-managed
    environment.
    """


class Display(BaseModel):
    icon: Optional[str] = None

    icon_color: Optional[str] = None


class Model(BaseModel):
    id: Optional[str] = None
    """Model id from GET /v1/fleet/models.

    Built-in ids are `provider:model` (e.g. anthropic:claude-sonnet-4-6); workspace
    (custom) models use the workspace model id.
    """


class Options(BaseModel):
    trace_inputs_outputs: Optional[bool] = None
    """Whether the agent records run inputs/outputs to its tracing project."""

    user_timezone: Optional[str] = None
    """Default IANA timezone for runs that don't supply one (e.g.

    trigger-fired runs with no browser). Interactive runs inject the live timezone
    per-run and override this. Defaults to UTC on create when omitted.
    """


class Owner(BaseModel):
    id: Optional[str] = None

    name: Optional[str] = None


class PermissionsSharedUsers(BaseModel):
    """Per-user access grants, applied on top of `visibility`."""

    read: Optional[List[str]] = None
    """User IDs that can view the agent."""

    run: Optional[List[str]] = None
    """User IDs that can view and run the agent."""

    update: Optional[List[str]] = None
    """Deprecated: use `write`.

    Accepted on input and echoed on output for backwards compatibility; `update` and
    `write` resolve to the same users.
    """

    write: Optional[List[str]] = None
    """User IDs that can view, run, and edit the agent."""


class Permissions(BaseModel):
    identity: Optional[Literal["personal", "shared"]] = None
    """Whose credentials the agent runs with.

    `personal` (the default) uses the calling user's own credentials; `shared` uses
    a fixed, shared set of credentials, so every caller runs the agent as the same
    account.
    """

    shared_users: Optional[PermissionsSharedUsers] = None
    """Per-user access grants, applied on top of `visibility`."""

    tenant_access_level: Optional[Literal["read", "run", "write"]] = None
    """
    Access level every workspace member gets when `visibility` is `tenant`. `read`
    (the default) allows viewing, `run` adds running, and `write` adds editing; each
    level includes the ones before it.
    """

    visibility: Optional[Literal["tenant", "user"]] = None
    """Where the agent is published.

    `user` (the default) keeps it private to its owner; `tenant` publishes it to the
    whole workspace, where every member gets `tenant_access_level`.
    """


class Tracing(BaseModel):
    """The tracing project the agent's runs are traced to."""

    mode: Optional[Literal["dedicated", "fleet"]] = None
    """
    `dedicated` when the agent traces to its own project; `fleet` when it traces to
    the workspace's shared `fleet` project.
    """

    project_id: Optional[str] = None
    """The tracing project's ID. Set only in `dedicated` mode."""

    project_name: Optional[str] = None
    """The tracing project's name."""


class AgentListResponse(BaseModel):
    id: Optional[str] = None

    access_level: Optional[Literal["read", "run", "write"]] = None
    """The caller's access level on this agent."""

    archived_at: Optional[datetime] = None

    backend: Optional[Backend] = None

    can_manage: Optional[bool] = None
    """True when the caller may share or delete this agent.

    Set only when per-resource grants are enabled.
    """

    created_at: Optional[datetime] = None

    description: Optional[str] = None

    display: Optional[Display] = None

    extras: Optional[Dict[str, object]] = None

    is_owner: Optional[bool] = None
    """True when the caller owns this agent."""

    locked: Optional[bool] = None
    """True when a workspace admin has locked the agent.

    A locked agent can't start runs or call tools.
    """

    locked_at: Optional[datetime] = None

    locked_by: Optional[str] = None
    """The user who locked the agent. Empty when a service API key locked it."""

    locked_by_api_key_id: Optional[str] = None
    """The service API key that locked the agent, when no user did."""

    model: Optional[Model] = None

    name: Optional[str] = None

    options: Optional[Options] = None

    owner: Optional[Owner] = None

    owner_id: Optional[str] = None

    permissions: Optional[Permissions] = None

    tracing: Optional[Tracing] = None
    """The tracing project the agent's runs are traced to."""

    updated_at: Optional[datetime] = None
