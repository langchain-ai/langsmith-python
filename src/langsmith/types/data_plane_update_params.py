# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Iterable
from typing_extensions import TypedDict

from .._types import SequenceNotStr

__all__ = ["DataPlaneUpdateParams", "Firewall", "FleetOidc", "Ingress", "SandboxHosts", "Ttl"]


class DataPlaneUpdateParams(TypedDict, total=False):
    firewall: Firewall
    """Firewall changes the outbound firewall.

    AWS only; fails when the firewall is disabled. Omitted fields keep their value.
    """

    fleet_oidc: FleetOidc
    """FleetOIDC changes the Fleet OIDC authentication settings.

    Not supported for GCP data planes. Omitted fields keep their value.
    """

    ingress: Ingress
    """
    Ingress is supported for AWS and GCP data planes. Ingress replaces the current
    allowed source CIDR list.
    """

    maintenance_window: str
    """
    MaintenanceWindow is a weekly UTC window such as sun:02:00-sun:04:00, starting
    on the hour. It lasts 2 hours on AWS and GCP, or 4 hours on Azure.
    """

    sandbox_hosts: SandboxHosts
    """SandboxHosts changes the sandbox host pool size.

    AWS only; fails when sandboxes are off. Omitted fields keep their value.
    """

    ttl: Ttl
    """TTL changes blob retention.

    Not supported for GCP data planes. Omitted fields keep their value.
    """


class Firewall(TypedDict, total=False):
    """Firewall changes the outbound firewall.

    AWS only; fails when the firewall is disabled. Omitted fields keep their value.
    """

    allow_http: bool
    """AllowHTTP allows outbound plain HTTP in addition to HTTPS.

    Keeps its value when omitted.
    """

    allowed_cidrs: Dict[str, Iterable[int]]
    """
    AllowedCidrs replaces the map of IPv4 CIDRs that workloads may reach to their
    allowed TCP ports: up to 500 CIDRs, each with 1 to 20 unique ports. Keeps its
    value when omitted.
    """

    allowed_domains: SequenceNotStr[str]
    """
    AllowedDomains replaces the domains that workloads may reach: up to 500 unique
    lowercase domains, including .aws.langchain-byoc.com. A leading dot also matches
    subdomains. Keeps its value when omitted.
    """


class FleetOidc(TypedDict, total=False):
    """FleetOIDC changes the Fleet OIDC authentication settings.

    Not supported for GCP data planes. Omitted fields keep their value.
    """

    audience: str
    """Audience is the audience that tokens must carry. Keeps its value when omitted."""

    email_claim: str
    """EmailClaim is the token claim that holds the user email.

    Keeps its value when omitted.
    """

    groups_claim: str
    """GroupsClaim is the token claim that holds the user groups.

    Keeps its value when omitted.
    """

    is_enabled: bool
    """Enabled turns Fleet OIDC on or off.

    Enabling requires issuer_url and audience, already set or sent here. Keeps its
    value when omitted.
    """

    issuer_url: str
    """
    IssuerURL is the provider's HTTPS issuer URL, without credentials, query or
    fragment. Keeps its value when omitted.
    """

    provider: str
    """Provider is a label for the identity provider. Keeps its value when omitted."""

    subject_claim: str
    """SubjectClaim is the token claim that identifies the user.

    Keeps its value when omitted.
    """

    tenant_claim: str
    """TenantClaim is the claim that selects a workspace through tenant_mappings.

    Required when enabled with mappings. Keeps its value when omitted.
    """

    tenant_mappings: Dict[str, str]
    """TenantMappings maps tenant claim values to workspace UUIDs, at most 500.

    Replaces the whole map; an empty object clears it. Keeps its value when omitted.
    """


class Ingress(TypedDict, total=False):
    """
    Ingress is supported for AWS and GCP data planes.
    Ingress replaces the current allowed source CIDR list.
    """

    allowed_source_cidrs: SequenceNotStr[str]
    """IPv4 CIDR blocks allowed to reach the data plane load balancer on port 443.

    Empty allows all sources. On AWS, a private load balancer also always allows the
    data plane VPC CIDR. On GCP, the load balancer also always allows the cluster's
    node and pod CIDRs.
    """


class SandboxHosts(TypedDict, total=False):
    """SandboxHosts changes the sandbox host pool size.

    AWS only; fails when sandboxes are off. Omitted fields keep their value.
    """

    headroom_hosts: int
    """
    HeadroomHosts is how many empty hosts are kept ready above current need, from 0
    to max_hosts. Keeps its value when omitted.
    """

    max_hosts: int
    """
    MaxHosts is the most sandbox hosts the pool scales up to, at least min_hosts and
    at most max_hosts_limit. Keeps its value when omitted.
    """

    min_hosts: int
    """
    MinHosts is the fewest sandbox hosts kept running, at least 1 and at most
    max_hosts. Keeps its value when omitted.
    """


class Ttl(TypedDict, total=False):
    """TTL changes blob retention.

    Not supported for GCP data planes. Omitted fields keep their value.
    """

    enabled: bool
    """Enabled turns blob retention on or off. Keeps its value when omitted."""

    long_days: int
    """LongDays is the long blob retention period in days.

    Must be greater than zero. Keeps its value when omitted.
    """

    short_days: int
    """
    ShortDays is the short retention in days, greater than zero and at most
    long_days (the stored value when long_days is omitted). Keeps its value when
    omitted.
    """
