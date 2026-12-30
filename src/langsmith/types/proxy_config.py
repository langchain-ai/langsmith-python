# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from typing_extensions import Literal, TypeAlias

from .._models import BaseModel

__all__ = [
    "ProxyConfig",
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


class AccessControl(BaseModel):
    allow_list: Optional[List[str]] = None

    deny_list: Optional[List[str]] = None


class CallbackRequestHeader(BaseModel):
    name: str

    type: Literal["plaintext", "opaque", "workspace_secret"]

    is_set: Optional[bool] = None

    value: Optional[str] = None


class Callback(BaseModel):
    ttl_seconds: int

    url: str

    attribution_headers: Optional[List[str]] = None
    """
    AttributionHeaders selects required all-egress response headers instead of
    destination credentials; omit match_hosts and full_request, and return
    expires_at with the headers.
    """

    full_request: Optional[bool] = None

    match_hosts: Optional[List[str]] = None

    request_headers: Optional[List[CallbackRequestHeader]] = None


class OutboundRequestHeader(BaseModel):
    name: str

    type: Literal["plaintext", "opaque", "workspace_secret"]

    is_set: Optional[bool] = None

    value: Optional[str] = None


class Outbound(BaseModel):
    """
    Outbound is the sandbox's outbound handler: an endpoint the proxy asks what to do with HTTP(S) egress that no access list, rule or callback has decided. The handler answers tunnel, forward, inspect, respond or deny; it is never asked about LangSmith or the platform's own hosts.
    """

    url: str
    """URL is the handler's endpoint, validated as a callback URL."""

    intercept_https: Optional[bool] = None
    """
    InterceptHTTPS lets the handler answer forward, inspect or respond for HTTPS
    destinations, which terminates TLS for them with the proxy's CA. When false the
    handler can only tunnel or deny an HTTPS destination.
    """

    request_headers: Optional[List[OutboundRequestHeader]] = None
    """RequestHeaders are sent verbatim on every call to URL.

    Plaintext or opaque; workspace secrets are not allowed.
    """

    timeout_seconds: Optional[int] = None
    """
    TimeoutSeconds bounds each call to URL; on timeout the request is refused
    with 502. Default 10.
    """

    ttl_seconds: Optional[int] = None
    """
    TTLSeconds is how long an answer is cached when it names no ttl_seconds of its
    own; 0 disables caching. Default 60.
    """


class RuleAwsSandboxesProxyAwsRoleConfig(BaseModel):
    role_arn: str
    """
    IAM role to assume with AssumeRoleWithWebIdentity, using a short-lived OIDC
    token LangSmith signs for this workspace. The role's trust policy must trust
    LangSmith's issuer for the token subject. Credentials renew automatically, and
    access follows the role's effective AWS permissions. Mutually exclusive with
    static keys, and cannot be changed after creation.
    """

    session_tags: Optional[Dict[str, str]] = None
    """
    SessionTags are AWS session tags on the role session, for role policies that
    scope access with `${aws:PrincipalTag/<key>}`. The role's trust policy must
    allow sts:TagSession. At most 50; keys are 1-128 and values 1-256 letters,
    numbers, spaces or \\__.:=+-@ (keys may also contain /); keys starting with aws:
    or langsmith: are reserved. Only valid with role_arn, and cannot be changed
    after creation.
    """

    subject_scope: Optional[str] = None
    """
    SubjectScope picks the token subject the role trusts: "workspace" (the default)
    or `"tag:<tag value id>"`, which must be one of the sandbox's tag_value_ids.
    Only valid with role_arn.
    """


class RuleAwsSandboxesProxyAwsStaticConfigAccessKeyID(BaseModel):
    type: Literal["plaintext", "opaque", "workspace_secret"]

    is_set: Optional[bool] = None

    value: Optional[str] = None


class RuleAwsSandboxesProxyAwsStaticConfigSecretAccessKey(BaseModel):
    type: Literal["plaintext", "opaque", "workspace_secret"]

    is_set: Optional[bool] = None

    value: Optional[str] = None


class RuleAwsSandboxesProxyAwsStaticConfig(BaseModel):
    access_key_id: RuleAwsSandboxesProxyAwsStaticConfigAccessKeyID

    secret_access_key: RuleAwsSandboxesProxyAwsStaticConfigSecretAccessKey

    role_arn: Optional[Literal[""]] = None
    """
    IAM role to assume with AssumeRoleWithWebIdentity, using a short-lived OIDC
    token LangSmith signs for this workspace. The role's trust policy must trust
    LangSmith's issuer for the token subject. Credentials renew automatically, and
    access follows the role's effective AWS permissions. Mutually exclusive with
    static keys, and cannot be changed after creation.
    """


RuleAws: TypeAlias = Union[RuleAwsSandboxesProxyAwsRoleConfig, RuleAwsSandboxesProxyAwsStaticConfig]


class RuleAzureSandboxesProxyAzureWorkloadIdentityConfig(BaseModel):
    client_id: str
    """
    ClientID is the application (client) ID, a GUID, of the app registration or
    user-assigned managed identity whose federated identity credential trusts
    LangSmith's issuer. Required with tenant_id.
    """

    tenant_id: str
    """TenantID is the Entra tenant (directory) ID, a GUID.

    Setting it selects workload identity: LangSmith signs an OIDC token for this
    workspace and exchanges it at Entra ID for access tokens of client_id, so no
    secret is stored. Cannot be changed after creation.
    """

    resources: Optional[
        List[
            Literal[
                "https://storage.azure.com",
                "https://vault.azure.net",
                "https://management.azure.com",
                "https://cognitiveservices.azure.com",
            ]
        ]
    ] = None
    """
    Resources narrows the Entra resources access tokens are obtained for, from
    https://storage.azure.com, https://vault.azure.net, https://management.azure.com
    and https://cognitiveservices.azure.com. Defaults to all of them. Only valid
    with tenant_id.
    """

    subject_scope: Optional[str] = None
    """
    SubjectScope picks the token subject the federated credential trusts:
    "workspace" (the default) or `"tag:<tag value id>"`, which must be one of the
    sandbox's tag_value_ids. Only valid with tenant_id.
    """


class RuleAzureSandboxesProxyAzureAccountKeyConfigAccountKey(BaseModel):
    type: Literal["plaintext", "opaque", "workspace_secret"]

    is_set: Optional[bool] = None

    value: Optional[str] = None


class RuleAzureSandboxesProxyAzureAccountKeyConfig(BaseModel):
    account_key: RuleAzureSandboxesProxyAzureAccountKeyConfigAccountKey

    storage_account: str
    """
    StorageAccount is the storage account static credentials authenticate to:
    requests to its blob, dfs, queue, table and file endpoints. Requires exactly one
    of account_key (requests are signed with SharedKey) or sas_token (appended to
    each request).
    """


class RuleAzureSandboxesProxyAzureSasConfigSasToken(BaseModel):
    type: Literal["plaintext", "opaque", "workspace_secret"]

    is_set: Optional[bool] = None

    value: Optional[str] = None


class RuleAzureSandboxesProxyAzureSasConfig(BaseModel):
    sas_token: RuleAzureSandboxesProxyAzureSasConfigSasToken

    storage_account: str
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


class RuleGcpSandboxesProxyGcpWorkloadIdentityConfig(BaseModel):
    workload_identity_provider: str
    """
    WorkloadIdentityProvider federates an OIDC token LangSmith signs for this
    workspace through Workload Identity Federation instead of a service account key.
    Use the full resource name:
    `//iam.googleapis.com/projects/<number>/locations/global/workloadIdentityPools/<pool>/providers/<provider>`.
    Cannot be changed after creation.
    """

    scopes: Optional[List[str]] = None
    """Scopes are the OAuth scopes requested for the access token.

    Omit them to use https://www.googleapis.com/auth/cloud-platform.
    """

    service_account_email: Optional[str] = None
    """
    ServiceAccountEmail is the service account to impersonate with the federated
    token. Omit it to use the federated principal directly.
    """

    subject_scope: Optional[str] = None
    """
    SubjectScope picks the token subject the provider trusts: "workspace" (the
    default) or `"tag:<tag value id>"`, which must be one of the sandbox's
    tag_value_ids. Only valid with workload_identity_provider.
    """


class RuleGcpSandboxesProxyGcpServiceAccountConfigServiceAccountJson(BaseModel):
    type: Literal["plaintext", "opaque", "workspace_secret"]

    is_set: Optional[bool] = None

    value: Optional[str] = None


class RuleGcpSandboxesProxyGcpServiceAccountConfig(BaseModel):
    service_account_json: RuleGcpSandboxesProxyGcpServiceAccountConfigServiceAccountJson

    scopes: Optional[List[str]] = None
    """Scopes are the OAuth scopes requested for the access token.

    Omit them to use https://www.googleapis.com/auth/cloud-platform.
    """


RuleGcp: TypeAlias = Union[RuleGcpSandboxesProxyGcpWorkloadIdentityConfig, RuleGcpSandboxesProxyGcpServiceAccountConfig]


class RuleHeader(BaseModel):
    name: str

    type: Literal["plaintext", "opaque", "workspace_secret"]

    is_set: Optional[bool] = None

    value: Optional[str] = None


class RuleRewrite(BaseModel):
    port: int

    credentials: Optional[Literal["strip", "redact", "keep"]] = None
    """
    Credentials is what happens to credential headers the sandbox sent, such as
    Authorization and Cookie: "strip" (the default) removes them, "redact" keeps
    each with its value replaced by "redacted" (after an auth scheme such as "Bearer
    "), and "keep" forwards them unchanged.
    """

    host: Optional[str] = None
    """Host is an HTTPS destination. Exactly one of host and sandbox is set."""

    sandbox: Optional[str] = None
    """Sandbox is the name or ID of a sandbox to send requests to, over plain HTTP.

    A sandbox link from this sandbox to that sandbox's port must exist. Exactly one
    of host and sandbox is set.
    """


class Rule(BaseModel):
    name: str

    aws: Optional[RuleAws] = None

    azure: Optional[RuleAzure] = None

    description: Optional[str] = None
    """
    Description says what this rule lets the sandbox reach, so an agent driving the
    sandbox can be told its capabilities. At most 1024 characters.
    """

    enabled: Optional[bool] = None

    env_vars: Optional[Dict[str, str]] = None
    """
    EnvVars are plaintext env vars set for every command in the sandbox while this
    rule is enabled. Use them for tools that refuse to run unless a credential env
    var is present (e.g. gh needs GH_TOKEN) even though this rule injects the real
    credential on the wire — set a dummy value here so the command starts. Explicit
    per-sandbox env_vars win over these, and provider-managed (AWS/GCP) vars win
    over both.
    """

    gcp: Optional[RuleGcp] = None

    headers: Optional[List[RuleHeader]] = None

    match_headers: Optional[List[str]] = None
    """
    MatchHeaders restricts a header injection or rewrite rule to requests carrying
    every listed header, each written "name: value" with a lowercase name and an
    exact value. Pair with headers of the same name to swap a placeholder the
    sandbox sends (e.g. "authorization: Bearer account-b") for a real credential, so
    one host can serve several accounts. Rules are evaluated in order and the first
    match wins.
    """

    match_hosts: Optional[List[str]] = None
    """MatchHosts lists the hosts a header injection, rewrite, or relay rule covers.

    AWS and GCP rules match their provider's hosts built in; there MatchHosts
    optionally narrows them to the listed hosts (e.g. "sts.amazonaws.com",
    "bigquery.googleapis.com"), and when empty the rule covers every host the
    provider can authenticate. A host no rule covers is passed through without TLS
    interception. Azure rules do not accept it. A relay rule may also list IP
    addresses and CIDR blocks (10.0.0.0/8), which match connections the sandbox
    makes to an IP address rather than a name.
    """

    match_paths: Optional[List[str]] = None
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

    match_port: Optional[int] = None

    match_scheme: Optional[Literal["https"]] = None

    relay_id: Optional[str] = None
    """
    RelayID is the ID of the LangSmith relay (a connection of kind relay) that
    carries connections to match_hosts when type is relay. Those connections leave
    from the relay's connector, and its network and IP, instead of the sandbox host.
    Access control still applies first, the first enabled matching relay rule wins,
    and a matched host never falls back to a direct connection.
    """

    rewrite: Optional[RuleRewrite] = None

    type: Optional[str] = None
    """
    Type selects the rule action; attribution adds up to 16 literal plaintext X-
    metadata headers to every proxy-handled HTTP(S) destination, independently of
    credential rules. At most one attribution rule is allowed, without matching,
    provider, relay, rewrite or environment fields.
    """


class ProxyConfig(BaseModel):
    access_control: Optional[AccessControl] = None

    callbacks: Optional[List[Callback]] = None

    description: Optional[str] = None
    """
    Description says what this configuration as a whole lets the sandbox reach,
    complementing the per-rule descriptions. At most 1024 characters.
    """

    no_proxy: Optional[List[str]] = None

    outbound: Optional[Outbound] = None
    """
    Outbound is the sandbox's outbound handler: an endpoint the proxy asks what to
    do with HTTP(S) egress that no access list, rule or callback has decided. The
    handler answers tunnel, forward, inspect, respond or deny; it is never asked
    about LangSmith or the platform's own hosts.
    """

    rules: Optional[List[Rule]] = None
