# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = [
    "DataPlane",
    "CustomDomain",
    "CustomDomainDNSRecord",
    "Firewall",
    "FleetOidc",
    "ImageRegistry",
    "Ingress",
    "ProvisioningSettings",
    "ProvisioningSettingsByoiam",
    "ProvisioningSettingsByovpc",
    "SandboxHosts",
    "Ttl",
    "Workspace",
]


class CustomDomainDNSRecord(BaseModel):
    name: Optional[str] = None
    """Name is the record's fully qualified name."""

    type: Optional[Literal["A", "CNAME"]] = None
    """Type is the record type: A or CNAME."""

    value: Optional[str] = None
    """Value is the IP address of an A record, or the target of a CNAME record."""


class CustomDomain(BaseModel):
    certificate_secret_id: Optional[str] = None
    """
    CertificateSecretID is the Secret Manager secret with the customer's
    certificate.
    """

    dns_records: Optional[List[CustomDomainDNSRecord]] = None
    """DNSRecords are the records to add in the hostname's DNS zone.

    Each appears once its value is known, so the list fills in during provisioning.
    Omitted when the data plane's live state cannot be read.
    """

    hostname: Optional[str] = None
    """Hostname is the customer hostname, such as langsmith.example.com."""


class Firewall(BaseModel):
    allow_http: bool
    """AllowHTTP is whether outbound plain HTTP is allowed in addition to HTTPS."""

    allowed_cidrs: Dict[str, List[int]]
    """
    AllowedCidrs maps each IPv4 CIDR that workloads may reach to the TCP ports
    allowed on it.
    """

    allowed_domains: List[str]
    """AllowedDomains are the domains that workloads may reach."""


class FleetOidc(BaseModel):
    audience: str
    """Audience is the audience that tokens must carry. Required when enabled."""

    email_claim: str
    """EmailClaim is the token claim that holds the user email. Defaults to email."""

    groups_claim: str
    """GroupsClaim is the token claim that holds the user groups. Defaults to groups."""

    is_enabled: bool
    """Enabled is whether Fleet accepts tokens from the OIDC provider."""

    issuer_url: str
    """
    IssuerURL is the provider's HTTPS issuer URL, without credentials, query or
    fragment. Required when enabled.
    """

    provider: str
    """Provider is a label for the identity provider. Defaults to custom-oidc."""

    subject_claim: str
    """SubjectClaim is the token claim that identifies the user. Defaults to sub."""

    tenant_claim: str
    """TenantClaim is the claim that selects a workspace through tenant_mappings.

    Required when enabled with mappings.
    """

    tenant_mappings: Dict[str, str]
    """TenantMappings maps tenant claim values to workspace UUIDs.

    At most 500 mappings.
    """


class ImageRegistry(BaseModel):
    """
    ImageRegistry is the customer's repository a GCP data plane pulls LangSmith's images from. Omitted when it pulls them from LangSmith's registry.
    """

    location: str
    """Location is the repository's location, such as us-central1."""

    repository_id: str
    """
    RepositoryID is the repository's ID: 1 to 63 lowercase letters, digits or
    hyphens, starting with a letter and ending with a letter or digit.
    """


class Ingress(BaseModel):
    allowed_source_cidrs: Optional[List[str]] = None
    """IPv4 CIDR blocks allowed to reach the data plane load balancer on port 443.

    Empty allows all sources. On AWS, a private load balancer also always allows the
    data plane VPC CIDR. On GCP, the load balancer also always allows the cluster's
    node and pod CIDRs.
    """


class ProvisioningSettingsByoiam(BaseModel):
    """BYOIAM reports customer-managed IAM on AWS and Azure data planes."""

    is_enabled: Optional[bool] = None
    """True when the customer created the data plane IAM resources."""


class ProvisioningSettingsByovpc(BaseModel):
    """BYOVPC is the existing customer VPC that the data plane uses."""

    private_app_subnet_ids: Optional[List[str]] = None
    """
    PrivateAppSubnetIDs are 2 or 3 unique private subnets for application workloads.
    """

    private_db_subnet_ids: Optional[List[str]] = None
    """PrivateDBSubnetIDs are 2 or 3 unique private subnets for databases.

    They may repeat private_app_subnet_ids.
    """

    public_subnet_ids: Optional[List[str]] = None
    """
    PublicSubnetIDs are up to 3 public subnets for an internet-facing load balancer,
    required when public_load_balancer is true. They cannot also be private subnets.
    """

    vpc_id: Optional[str] = None
    """VPCID is the ID of the existing VPC, for example vpc-0123456789abcdef0."""


class ProvisioningSettings(BaseModel):
    additional_tags: Optional[Dict[str, str]] = None
    """AdditionalTags are the customer tags on the cloud resources.

    GCP data planes have none.
    """

    azure_entra_tenant_id: Optional[str] = None
    """EntraTenantID is the Microsoft Entra tenant of the resource group."""

    byoiam: Optional[ProvisioningSettingsByoiam] = None
    """BYOIAM reports customer-managed IAM on AWS and Azure data planes."""

    byovpc: Optional[ProvisioningSettingsByovpc] = None
    """BYOVPC is the existing customer VPC that the data plane uses."""

    cloud: Optional[Literal["AWS", "AZURE", "GCP"]] = None
    """Cloud is the cloud provider of the data plane: AWS, AZURE or GCP."""

    gcp_project_id: Optional[str] = None
    """ProjectID is the customer project that hosts the data plane."""

    is_eks_api_privatelink_disabled: Optional[bool] = None
    """
    IsEKSAPIPrivateLinkDisabled is true when the EKS API is public, limited to
    LangSmith control-plane egress IPs, instead of PrivateLink.
    """

    is_gcp_byoiam_enabled: Optional[bool] = None
    """
    IsGCPBYOIAMEnabled is true when the customer created the data plane service
    accounts. It has its own name because AWS has the byoiam object.
    """

    is_public_load_balancer: Optional[bool] = None
    """
    IsPublicLoadBalancer is true when the data plane load balancer is
    internet-facing.
    """

    is_sandboxes_enabled: Optional[bool] = None
    """IsSandboxesEnabled is whether sandboxes are turned on."""

    load_balancer_type: Optional[Literal["NLB", "ALB"]] = None
    """LoadBalancerType is the load balancer in front of the data plane ingress."""

    provisioner_service_account: Optional[str] = None
    """
    ProvisionerServiceAccount is the customer service account that the control plane
    impersonates.
    """

    resource_group_id: Optional[str] = None
    """
    ResourceGroupID is /subscriptions/<subscription ID>/resourceGroups/<name>, the
    group of the data plane.
    """

    role_arn: Optional[str] = None
    """
    RoleARN is the customer IAM role that LangSmith assumes to manage the data
    plane.
    """

    trace_storage: Optional[Literal["CLICKHOUSE", "SMITHDB"]] = None
    """TraceStorage is the run and trace store.

    It is SMITHDB when SmithDB is enabled and serves queries, and CLICKHOUSE
    otherwise, including for data planes created before this setting existed.
    """

    vpc_cidr: Optional[str] = None
    """
    VPCCIDR is the effective AWS VPC, Azure VNet, or GCP VPC network CIDR, including
    for customer-managed VPCs.
    """


class SandboxHosts(BaseModel):
    """SandboxHosts sizes the pool of hosts that run sandboxes.

    AWS only; omitted when sandboxes are off.
    """

    headroom_hosts: int
    """HeadroomHosts is how many empty hosts are kept ready above current need."""

    max_hosts: int
    """MaxHosts is the most sandbox hosts the pool scales up to."""

    max_hosts_limit: int
    """MaxHostsLimit is the highest max_hosts this data plane accepts.

    Contact LangChain to raise it.
    """

    min_hosts: int
    """MinHosts is the fewest sandbox hosts kept running, even when no sandboxes run.

    Raise it before a large burst so sandboxes start without waiting for new hosts.
    """


class Ttl(BaseModel):
    enabled: bool
    """Enabled is whether blob retention applies."""

    long_days: int
    """LongDays is the long blob retention period in days."""

    short_days: int
    """ShortDays is the short blob retention period in days."""


class Workspace(BaseModel):
    id: Optional[str] = None

    name: Optional[str] = None


class DataPlane(BaseModel):
    id: Optional[str] = None

    api_url: Optional[str] = None

    created_at: Optional[str] = None

    custom_domain: Optional[CustomDomain] = None

    firewall: Optional[Firewall] = None

    fleet_oidc: Optional[FleetOidc] = None

    image_registry: Optional[ImageRegistry] = None
    """
    ImageRegistry is the customer's repository a GCP data plane pulls LangSmith's
    images from. Omitted when it pulls them from LangSmith's registry.
    """

    ingress: Optional[Ingress] = None

    maintenance_window: Optional[str] = None

    name: Optional[str] = None

    provisioning_settings: Optional[ProvisioningSettings] = None

    region: Optional[str] = None

    sandbox_hosts: Optional[SandboxHosts] = None
    """SandboxHosts sizes the pool of hosts that run sandboxes.

    AWS only; omitted when sandboxes are off.
    """

    status: Optional[
        Literal[
            "requested",
            "provisioning",
            "provisioning_failed",
            "active",
            "updating",
            "inactive",
            "deprovisioning",
            "deleted",
            "revoked",
        ]
    ] = None

    status_updated_at: Optional[str] = None

    ttl: Optional[Ttl] = None

    workspaces: Optional[List[Workspace]] = None
