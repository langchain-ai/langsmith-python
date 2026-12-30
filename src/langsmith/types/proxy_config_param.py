# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Iterable
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from .._types import SequenceNotStr

__all__ = [
    "ProxyConfigParam",
    "AccessControl",
    "Callback",
    "CallbackRequestHeader",
    "Outbound",
    "OutboundRequestHeader",
    "Rule",
    "RuleAws",
    "RuleAwsSandboxesProxyAwsRoleConfig",
    "RuleAwsSandboxesProxyAwsStaticConfig",
    "RuleAwsSandboxesProxyAwsStaticConfigAccessKeyID",
    "RuleAwsSandboxesProxyAwsStaticConfigSecretAccessKey",
    "RuleAzure",
    "RuleAzureSandboxesProxyAzureWorkloadIdentityConfig",
    "RuleAzureSandboxesProxyAzureAccountKeyConfig",
    "RuleAzureSandboxesProxyAzureAccountKeyConfigAccountKey",
    "RuleAzureSandboxesProxyAzureSasConfig",
    "RuleAzureSandboxesProxyAzureSasConfigSasToken",
    "RuleGcp",
    "RuleGcpSandboxesProxyGcpWorkloadIdentityConfig",
    "RuleGcpSandboxesProxyGcpServiceAccountConfig",
    "RuleGcpSandboxesProxyGcpServiceAccountConfigServiceAccountJson",
    "RuleHeader",
    "RuleRewrite",
]


class AccessControl(TypedDict, total=False):
    allow_list: SequenceNotStr[str]

    deny_list: SequenceNotStr[str]


class CallbackRequestHeader(TypedDict, total=False):
    name: Required[str]

    type: Required[Literal["plaintext", "opaque", "workspace_secret"]]

    is_set: bool

    value: str


class Callback(TypedDict, total=False):
    ttl_seconds: Required[int]

    url: Required[str]

    attribution_headers: SequenceNotStr[str]
    """
    AttributionHeaders selects required all-egress response headers instead of
    destination credentials; omit match_hosts and full_request, and return
    expires_at with the headers.
    """

    full_request: bool

    match_hosts: SequenceNotStr[str]

    request_headers: Iterable[CallbackRequestHeader]


class OutboundRequestHeader(TypedDict, total=False):
    name: Required[str]

    type: Required[Literal["plaintext", "opaque", "workspace_secret"]]

    is_set: bool

    value: str


class Outbound(TypedDict, total=False):
    """
    Outbound is the sandbox's outbound handler: an endpoint the proxy asks what to do with HTTP(S) egress that no access list, rule or callback has decided. The handler answers tunnel, forward, inspect, respond or deny; it is never asked about LangSmith or the platform's own hosts.
    """

    url: Required[str]
    """URL is the handler's endpoint, validated as a callback URL."""

    intercept_https: bool
    """
    InterceptHTTPS lets the handler answer forward, inspect or respond for HTTPS
    destinations, which terminates TLS for them with the proxy's CA. When false the
    handler can only tunnel or deny an HTTPS destination.
    """

    request_headers: Iterable[OutboundRequestHeader]
    """RequestHeaders are sent verbatim on every call to URL.

    Plaintext or opaque; workspace secrets are not allowed.
    """

    timeout_seconds: int
    """
    TimeoutSeconds bounds each call to URL; on timeout the request is refused
    with 502. Default 10.
    """

    ttl_seconds: int
    """
    TTLSeconds is how long an answer is cached when it names no ttl_seconds of its
    own; 0 disables caching. Default 60.
    """


class RuleAwsSandboxesProxyAwsRoleConfig(TypedDict, total=False):
    role_arn: Required[str]
    """
    IAM role to assume with AssumeRoleWithWebIdentity, using a short-lived OIDC
    token LangSmith signs for this workspace. The role's trust policy must trust
    LangSmith's issuer for the token subject. Credentials renew automatically, and
    access follows the role's effective AWS permissions. Mutually exclusive with
    static keys, and cannot be changed after creation.
    """

    session_tags: Dict[str, str]
    """
    SessionTags are AWS session tags on the role session, for role policies that
    scope access with `${aws:PrincipalTag/<key>}`. The role's trust policy must
    allow sts:TagSession. At most 50; keys are 1-128 and values 1-256 letters,
    numbers, spaces or \\__.:=+-@ (keys may also contain /); keys starting with aws:
    or langsmith: are reserved. Only valid with role_arn, and cannot be changed
    after creation.
    """

    subject_scope: str
    """
    SubjectScope picks the token subject the role trusts: "workspace" (the default)
    or `"tag:<tag value id>"`, which must be one of the sandbox's tag_value_ids.
    Only valid with role_arn.
    """


class RuleAwsSandboxesProxyAwsStaticConfigAccessKeyID(TypedDict, total=False):
    type: Required[Literal["plaintext", "opaque", "workspace_secret"]]

    is_set: bool

    value: str


class RuleAwsSandboxesProxyAwsStaticConfigSecretAccessKey(TypedDict, total=False):
    type: Required[Literal["plaintext", "opaque", "workspace_secret"]]

    is_set: bool

    value: str


class RuleAwsSandboxesProxyAwsStaticConfig(TypedDict, total=False):
    access_key_id: Required[RuleAwsSandboxesProxyAwsStaticConfigAccessKeyID]

    secret_access_key: Required[RuleAwsSandboxesProxyAwsStaticConfigSecretAccessKey]

    role_arn: Literal[""]
    """
    IAM role to assume with AssumeRoleWithWebIdentity, using a short-lived OIDC
    token LangSmith signs for this workspace. The role's trust policy must trust
    LangSmith's issuer for the token subject. Credentials renew automatically, and
    access follows the role's effective AWS permissions. Mutually exclusive with
    static keys, and cannot be changed after creation.
    """


RuleAws: TypeAlias = Union[RuleAwsSandboxesProxyAwsRoleConfig, RuleAwsSandboxesProxyAwsStaticConfig]


class RuleAzureSandboxesProxyAzureWorkloadIdentityConfig(TypedDict, total=False):
    client_id: Required[str]
    """
    ClientID is the application (client) ID, a GUID, of the app registration or
    user-assigned managed identity whose federated identity credential trusts
    LangSmith's issuer. Required with tenant_id.
    """

    tenant_id: Required[str]
    """TenantID is the Entra tenant (directory) ID, a GUID.

    Setting it selects workload identity: LangSmith signs an OIDC token for this
    workspace and exchanges it at Entra ID for access tokens of client_id, so no
    secret is stored. Cannot be changed after creation.
    """

    resources: List[
        Literal[
            "https://storage.azure.com",
            "https://vault.azure.net",
            "https://management.azure.com",
            "https://cognitiveservices.azure.com",
        ]
    ]
    """
    Resources narrows the Entra resources access tokens are obtained for, from
    https://storage.azure.com, https://vault.azure.net, https://management.azure.com
    and https://cognitiveservices.azure.com. Defaults to all of them. Only valid
    with tenant_id.
    """

    subject_scope: str
    """
    SubjectScope picks the token subject the federated credential trusts:
    "workspace" (the default) or `"tag:<tag value id>"`, which must be one of the
    sandbox's tag_value_ids. Only valid with tenant_id.
    """


class RuleAzureSandboxesProxyAzureAccountKeyConfigAccountKey(TypedDict, total=False):
    type: Required[Literal["plaintext", "opaque", "workspace_secret"]]

    is_set: bool

    value: str


class RuleAzureSandboxesProxyAzureAccountKeyConfig(TypedDict, total=False):
    account_key: Required[RuleAzureSandboxesProxyAzureAccountKeyConfigAccountKey]

    storage_account: Required[str]
    """
    StorageAccount is the storage account static credentials authenticate to:
    requests to its blob, dfs, queue, table and file endpoints. Requires exactly one
    of account_key (requests are signed with SharedKey) or sas_token (appended to
    each request).
    """


class RuleAzureSandboxesProxyAzureSasConfigSasToken(TypedDict, total=False):
    type: Required[Literal["plaintext", "opaque", "workspace_secret"]]

    is_set: bool

    value: str


class RuleAzureSandboxesProxyAzureSasConfig(TypedDict, total=False):
    sas_token: Required[RuleAzureSandboxesProxyAzureSasConfigSasToken]

    storage_account: Required[str]
    """
    StorageAccount is the storage account static credentials authenticate to:
    requests to its blob, dfs, queue, table and file endpoints. Requires exactly one
    of account_key (requests are signed with SharedKey) or sas_token (appended to
    each request).
    """


RuleAzure: TypeAlias = Union[
    RuleAzureSandboxesProxyAzureWorkloadIdentityConfig,
    RuleAzureSandboxesProxyAzureAccountKeyConfig,
    RuleAzureSandboxesProxyAzureSasConfig,
]


class RuleGcpSandboxesProxyGcpWorkloadIdentityConfig(TypedDict, total=False):
    workload_identity_provider: Required[str]
    """
    WorkloadIdentityProvider federates an OIDC token LangSmith signs for this
    workspace through Workload Identity Federation instead of a service account key.
    Use the full resource name:
    `//iam.googleapis.com/projects/<number>/locations/global/workloadIdentityPools/<pool>/providers/<provider>`.
    Cannot be changed after creation.
    """

    scopes: SequenceNotStr[str]
    """Scopes are the OAuth scopes requested for the access token.

    Omit them to use https://www.googleapis.com/auth/cloud-platform.
    """

    service_account_email: str
    """
    ServiceAccountEmail is the service account to impersonate with the federated
    token. Omit it to use the federated principal directly.
    """

    subject_scope: str
    """
    SubjectScope picks the token subject the provider trusts: "workspace" (the
    default) or `"tag:<tag value id>"`, which must be one of the sandbox's
    tag_value_ids. Only valid with workload_identity_provider.
    """


class RuleGcpSandboxesProxyGcpServiceAccountConfigServiceAccountJson(TypedDict, total=False):
    type: Required[Literal["plaintext", "opaque", "workspace_secret"]]

    is_set: bool

    value: str


class RuleGcpSandboxesProxyGcpServiceAccountConfig(TypedDict, total=False):
    service_account_json: Required[RuleGcpSandboxesProxyGcpServiceAccountConfigServiceAccountJson]

    scopes: SequenceNotStr[str]
    """Scopes are the OAuth scopes requested for the access token.

    Omit them to use https://www.googleapis.com/auth/cloud-platform.
    """


RuleGcp: TypeAlias = Union[RuleGcpSandboxesProxyGcpWorkloadIdentityConfig, RuleGcpSandboxesProxyGcpServiceAccountConfig]


class RuleHeader(TypedDict, total=False):
    name: Required[str]

    type: Required[Literal["plaintext", "opaque", "workspace_secret"]]

    is_set: bool

    value: str


class RuleRewrite(TypedDict, total=False):
    port: Required[int]

    credentials: Literal["strip", "redact", "keep"]
    """
    Credentials is what happens to credential headers the sandbox sent, such as
    Authorization and Cookie: "strip" (the default) removes them, "redact" keeps
    each with its value replaced by "redacted" (after an auth scheme such as "Bearer
    "), and "keep" forwards them unchanged.
    """

    host: str
    """Host is an HTTPS destination. Exactly one of host and sandbox is set."""

    sandbox: str
    """Sandbox is the name or ID of a sandbox to send requests to, over plain HTTP.

    A sandbox link from this sandbox to that sandbox's port must exist. Exactly one
    of host and sandbox is set.
    """


class Rule(TypedDict, total=False):
    name: Required[str]

    aws: RuleAws

    azure: RuleAzure

    description: str
    """
    Description says what this rule lets the sandbox reach, so an agent driving the
    sandbox can be told its capabilities. At most 1024 characters.
    """

    enabled: bool

    env_vars: Dict[str, str]
    """
    EnvVars are plaintext env vars set for every command in the sandbox while this
    rule is enabled. Use them for tools that refuse to run unless a credential env
    var is present (e.g. gh needs GH_TOKEN) even though this rule injects the real
    credential on the wire — set a dummy value here so the command starts. Explicit
    per-sandbox env_vars win over these, and provider-managed (AWS/GCP) vars win
    over both.
    """

    gcp: RuleGcp

    headers: Iterable[RuleHeader]

    match_headers: SequenceNotStr[str]
    """
    MatchHeaders restricts a header injection or rewrite rule to requests carrying
    every listed header, each written "name: value" with a lowercase name and an
    exact value. Pair with headers of the same name to swap a placeholder the
    sandbox sends (e.g. "authorization: Bearer account-b") for a real credential, so
    one host can serve several accounts. Rules are evaluated in order and the first
    match wins.
    """

    match_hosts: SequenceNotStr[str]
    """MatchHosts lists the hosts a header injection, rewrite, or relay rule covers.

    AWS and GCP rules match their provider's hosts built in; there MatchHosts
    optionally narrows them to the listed hosts (e.g. "sts.amazonaws.com",
    "bigquery.googleapis.com"), and when empty the rule covers every host the
    provider can authenticate. A host no rule covers is passed through without TLS
    interception. Azure rules do not accept it. A relay rule may also list IP
    addresses and CIDR blocks (10.0.0.0/8), which match connections the sandbox
    makes to an IP address rather than a name.
    """

    match_paths: SequenceNotStr[str]
    """
    MatchPaths restricts a header injection or rewrite rule to requests whose path
    matches one of the patterns, so one host can use a different credential per
    route. The path excludes the query string. A pattern is an exact path
    (`/v1/runs`); a prefix, written as the prefix followed by a slash and `*` or
    `**`, which matches any path starting with that prefix (the prefix `/v1` also
    matches `/v10`); a suffix, written as `*`, a slash, and then the ending, which
    matches any path that ends with that text (the ending `runs` also matches
    `/v1/xruns`); or `*` alone for every path. A wildcard in the middle of a path is
    not supported. An empty list matches every path. A request whose path is not
    canonical (a `.` or `..` segment, an empty segment such as `//`, a backslash, or
    a percent-encoded slash, backslash, or dot) matches no pattern. Rules are
    evaluated in order and the first match wins. Rejected on aws, gcp, azure, and
    relay rules.
    """

    match_port: int

    match_scheme: Literal["https"]

    relay_id: str
    """
    RelayID is the ID of the LangSmith relay (a connection of kind relay) that
    carries connections to match_hosts when type is relay. Those connections leave
    from the relay's connector, and its network and IP, instead of the sandbox host.
    Access control still applies first, the first enabled matching relay rule wins,
    and a matched host never falls back to a direct connection.
    """

    rewrite: RuleRewrite

    type: str
    """
    Type selects the rule action; attribution adds up to 16 literal plaintext X-
    metadata headers to every proxy-handled HTTP(S) destination, independently of
    credential rules. At most one attribution rule is allowed, without matching,
    provider, relay, rewrite or environment fields.
    """


class ProxyConfigParam(TypedDict, total=False):
    access_control: AccessControl

    callbacks: Iterable[Callback]

    description: str
    """
    Description says what this configuration as a whole lets the sandbox reach,
    complementing the per-rule descriptions. At most 1024 characters.
    """

    no_proxy: SequenceNotStr[str]

    outbound: Outbound
    """
    Outbound is the sandbox's outbound handler: an endpoint the proxy asks what to
    do with HTTP(S) egress that no access list, rule or callback has decided. The
    handler answers tunnel, forward, inspect, respond or deny; it is never asked
    about LangSmith or the platform's own hosts.
    """

    rules: Iterable[Rule]
