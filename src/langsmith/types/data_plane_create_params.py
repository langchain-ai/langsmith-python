# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from .._types import SequenceNotStr

__all__ = [
    "DataPlaneCreateParams",
    "AwsDataPlaneCreateRequest",
    "AwsDataPlaneCreateRequestAdditionalTag",
    "AwsDataPlaneCreateRequestByoiam",
    "AwsDataPlaneCreateRequestByoiamResourceNames",
    "AwsDataPlaneCreateRequestByovpc",
    "AwsDataPlaneCreateRequestCustomDomain",
    "AwsDataPlaneCreateRequestCustomerManagedKeys",
    "AwsDataPlaneCreateRequestIngress",
    "AzureDataPlaneCreateRequest",
    "AzureDataPlaneCreateRequestAdditionalTag",
    "AzureDataPlaneCreateRequestByoiam",
    "GcpDataPlaneCreateRequest",
    "GcpDataPlaneCreateRequestImageRegistry",
]


class AwsDataPlaneCreateRequest(TypedDict, total=False):
    name: Required[str]
    """
    Name is 1 to 24 lowercase letters, digits or hyphens, starting and ending with a
    letter or digit, not starting with internal, and unique in the organization. On
    GCP: at most 21 characters, starting with a letter.
    """

    region: Required[str]
    """Region must be a region that this control plane allows.

    On AWS it needs at least 2 availability zones.
    """

    role_arn: Required[str]
    """
    RoleARN is the customer IAM role that LangSmith assumes to create the data
    plane: arn:aws:iam::<account ID>:role/<name>.
    """

    additional_tags: Iterable[AwsDataPlaneCreateRequestAdditionalTag]
    """AdditionalTags go on every AWS resource that LangSmith creates.

    At most 40, with unique case-insensitive keys. Reserved keys such as Name,
    managed_by and aws:\\** are refused.
    """

    byoiam: AwsDataPlaneCreateRequestByoiam
    """
    BYOIAM uses IAM roles from the LangSmith BYOIAM Terraform module instead of
    roles that LangSmith creates. Off by default.
    """

    byovpc: AwsDataPlaneCreateRequestByovpc
    """BYOVPC deploys into an existing customer VPC instead of creating one.

    vpc_cidr must then be omitted.
    """

    custom_domain: AwsDataPlaneCreateRequestCustomDomain
    """CustomDomain serves the data plane at a customer hostname.

    It cannot change after creation.
    """

    customer_managed_keys: AwsDataPlaneCreateRequestCustomerManagedKeys
    """CustomerManagedKeys encrypts data plane storage with customer-managed KMS keys."""

    eks_api_privatelink_disabled: bool
    """
    Use a public EKS API endpoint restricted to LangSmith control-plane egress IPs
    instead of creating a managed PrivateLink endpoint service. Defaults to false.
    """

    ingress: AwsDataPlaneCreateRequestIngress
    """Ingress restricts inbound access to the data plane load balancer."""

    is_sandboxes_enabled: bool
    """SandboxesEnabled turns on sandboxes when the data plane is created.

    Defaults to false.
    """

    load_balancer_type: Literal["NLB", "ALB"]
    """LoadBalancerType is NLB (default) or ALB.

    Choose ALB to attach your own AWS WAF web ACL.
    """

    public_load_balancer: bool
    """PublicLoadBalancer makes the load balancer internet-facing.

    Defaults to false. When true on AWS with byovpc, public_subnet_ids is required.
    """

    tier: Literal["PROD", "DEV"]
    """Tier selects the initial size and availability of the data plane.

    DEV is smaller and not highly available. Defaults to PROD. The tier applies only
    at creation and is not returned when the data plane is read.
    """

    trace_storage: Literal["CLICKHOUSE", "SMITHDB"]
    """TraceStorage selects the run and trace store. Defaults to SMITHDB."""

    vpc_cidr: str
    """
    VPCCIDR is the IPv4 range of the network that LangSmith creates: a /16 to /18
    inside 10.0.0.0/8, 172.16.0.0/12 or 192.168.0.0/16. Required, except on AWS with
    byovpc, where it must be omitted. On GCP a /18 must not overlap 192.168.0.0/18.
    """


class AwsDataPlaneCreateRequestAdditionalTag(TypedDict, total=False):
    key: Required[str]

    value: str


class AwsDataPlaneCreateRequestByoiamResourceNames(TypedDict, total=False):
    """Custom names of the customer-managed IAM resources. Requires is_enabled."""

    karpenter_instance_profile_name: str
    """Name of the Karpenter node instance profile.

    Supply the module's karpenter_instance_profile_name output.
    """

    role_names: Dict[str, str]
    """Role names keyed by role, such as eks-cluster-role.

    Supply the module's role_names output.
    """


class AwsDataPlaneCreateRequestByoiam(TypedDict, total=False):
    """
    BYOIAM uses IAM roles from the LangSmith BYOIAM Terraform module instead of roles that LangSmith creates. Off by default.
    """

    is_enabled: bool
    """
    Use customer-managed IAM roles created by the LangSmith BYOIAM Terraform module.
    """

    resource_names: AwsDataPlaneCreateRequestByoiamResourceNames
    """Custom names of the customer-managed IAM resources. Requires is_enabled."""


class AwsDataPlaneCreateRequestByovpc(TypedDict, total=False):
    """BYOVPC deploys into an existing customer VPC instead of creating one.

    vpc_cidr must then be omitted.
    """

    private_app_subnet_ids: SequenceNotStr[str]
    """
    PrivateAppSubnetIDs are 2 or 3 unique private subnets for application workloads.
    """

    private_db_subnet_ids: SequenceNotStr[str]
    """PrivateDBSubnetIDs are 2 or 3 unique private subnets for databases.

    They may repeat private_app_subnet_ids.
    """

    public_subnet_ids: SequenceNotStr[str]
    """
    PublicSubnetIDs are up to 3 public subnets for an internet-facing load balancer,
    required when public_load_balancer is true. They cannot also be private subnets.
    """

    vpc_id: str
    """VPCID is the ID of the existing VPC, for example vpc-0123456789abcdef0."""


class AwsDataPlaneCreateRequestCustomDomain(TypedDict, total=False):
    """CustomDomain serves the data plane at a customer hostname.

    It cannot change after creation.
    """

    certificate_arn: Required[str]
    """
    CertificateARN is an ISSUED ACM certificate for hostname and \\**.hostname, in the
    data plane region and role_arn account, tagged managed_by=langsmith.
    """

    hostname: Required[str]
    """Hostname, such as langsmith.example.com.

    Point it and \\**.hostname at the load balancer. LangSmith creates no public DNS
    records.
    """


class AwsDataPlaneCreateRequestCustomerManagedKeys(TypedDict, total=False):
    """CustomerManagedKeys encrypts data plane storage with customer-managed KMS keys."""

    key_arn: str
    """
    KMS key ARN that encrypts S3, EBS, EKS secrets, RDS, ElastiCache, and Secrets
    Manager secrets. Must be in the data plane region.
    """

    service_key_arns: Dict[str, str]
    """KMS key ARNs keyed by service: s3, ebs, eks, rds, elasticache, or
    secretsmanager.

    Each overrides key_arn for its service. Without key_arn, services not listed
    keep AWS-managed encryption.
    """


class AwsDataPlaneCreateRequestIngress(TypedDict, total=False):
    """Ingress restricts inbound access to the data plane load balancer."""

    allowed_source_cidrs: SequenceNotStr[str]
    """IPv4 CIDR blocks allowed to reach the data plane load balancer on port 443.

    Empty allows all sources. On AWS, a private load balancer also always allows the
    data plane VPC CIDR. On GCP, the load balancer also always allows the cluster's
    node and pod CIDRs.
    """


class AzureDataPlaneCreateRequest(TypedDict, total=False):
    azure_entra_tenant_id: Required[str]
    """EntraTenantID is the Microsoft Entra tenant of the resource group."""

    name: Required[str]
    """
    Name is 1 to 24 lowercase letters, digits or hyphens, starting and ending with a
    letter or digit, not starting with internal, and unique in the organization. On
    GCP: at most 21 characters, starting with a letter.
    """

    region: Required[str]
    """Region must be a region that this control plane allows.

    On AWS it needs at least 2 availability zones.
    """

    resource_group_id: Required[str]
    """
    ResourceGroupID is /subscriptions/<subscription ID>/resourceGroups/<name>: the
    group that the LangSmith BYOC Terraform module created for this data plane. It
    must contain only the data plane Key Vault. LangSmith deletes the group when the
    data plane is deleted.
    """

    vpc_cidr: Required[str]
    """
    VPCCIDR is the IPv4 range of the network that LangSmith creates: a /16 to /18
    inside 10.0.0.0/8, 172.16.0.0/12 or 192.168.0.0/16. Required, except on AWS with
    byovpc, where it must be omitted. On GCP a /18 must not overlap 192.168.0.0/18.
    """

    additional_tags: Iterable[AzureDataPlaneCreateRequestAdditionalTag]
    """
    AdditionalTags are added to every Azure resource that LangSmith creates. Azure
    allows only 15 tags on DNS resources, so the limit is 14 plus the managed_by
    system tag.
    """

    byoiam: AzureDataPlaneCreateRequestByoiam
    """
    Use customer-managed identities created by the LangSmith BYOC Terraform module
    with byo_iam = true. LangSmith then needs no User Access Administrator
    assignment on the resource group.
    """

    custom_hostname: str
    """
    CustomHostname is the data plane hostname, such as langsmith.example.com. Write
    the certificate chain and the unencrypted PKCS#8 key as one PEM secret,
    langsmith-tls, in the data plane Key Vault. Point the hostname and \\**.hostname
    at the ingress address. LangSmith makes no DNS records and no certificates for
    it. It cannot change after creation. Omit it for
    <data plane ID>.<LangSmith BYOC zone>.
    """

    private_link: bool
    """
    PrivateLink adds an Azure Private Link Service, so private endpoints in other
    VNets reach the data plane without peering. Requires a private load balancer.
    Defaults to false.
    """

    public_load_balancer: bool
    """PublicLoadBalancer makes the load balancer internet-facing.

    Defaults to false. When true on AWS with byovpc, public_subnet_ids is required.
    """

    sandboxes_enabled: bool
    """SandboxesEnabled deploys LangSmith sandboxes in the data plane.

    Defaults to false: an idle sandbox host is one node that runs all the time.
    """

    tier: Literal["PROD", "DEV"]
    """Tier selects the initial size and availability of the data plane.

    PROD adds a zone-redundant PostgreSQL standby where the region supports it. DEV
    is smaller and not highly available. Defaults to PROD. The tier applies only at
    creation and is not returned when the data plane is read.
    """


class AzureDataPlaneCreateRequestAdditionalTag(TypedDict, total=False):
    key: Required[str]

    value: str


class AzureDataPlaneCreateRequestByoiam(TypedDict, total=False):
    """
    Use customer-managed identities created by the LangSmith BYOC Terraform
    module with byo_iam = true. LangSmith then needs no User Access
    Administrator assignment on the resource group.
    """

    is_enabled: bool
    """True when the customer created the data plane IAM resources."""


class GcpDataPlaneCreateRequest(TypedDict, total=False):
    gcp_project_id: Required[str]
    """ProjectID is the customer project that hosts the data plane."""

    name: Required[str]
    """
    Name is 1 to 24 lowercase letters, digits or hyphens, starting and ending with a
    letter or digit, not starting with internal, and unique in the organization. On
    GCP: at most 21 characters, starting with a letter.
    """

    provisioner_service_account: Required[str]
    """
    ProvisionerServiceAccount is the customer service account that the control plane
    impersonates to create the data plane resources. It must be in the project, and
    its description must be the organization's external ID.
    """

    region: Required[str]
    """Region must be a region that this control plane allows.

    On AWS it needs at least 2 availability zones.
    """

    vpc_cidr: Required[str]
    """
    VPCCIDR is the IPv4 range of the network that LangSmith creates: a /16 to /18
    inside 10.0.0.0/8, 172.16.0.0/12 or 192.168.0.0/16. Required, except on AWS with
    byovpc, where it must be omitted. On GCP a /18 must not overlap 192.168.0.0/18.
    """

    byoiam_enabled: bool
    """
    Use customer-managed service accounts created by the LangSmith GCP BYOC
    Terraform module with byo_iam = true.
    """

    certificate_secret_id: str
    """
    CertificateSecretID is a Secret Manager secret in gcp_project_id, whose ID
    starts with ls- and is at most 100 characters, with the customer's certificate
    for custom_hostname and \\**.custom_hostname: the certificate chain and the
    unencrypted private key as one PEM. The data plane reads its latest version
    every hour, so the customer renews it by adding a version. The data plane does
    not wait for it. Required with custom_hostname. It cannot change after creation.
    """

    custom_hostname: str
    """
    CustomHostname is the data plane hostname, such as langsmith.example.com.
    Requires certificate_secret_id. The data plane lists the DNS records to add: the
    hostname, and \\**.hostname for scale-to-zero deployments, to the ingress address.
    LangSmith makes no public DNS records and no certificate for it. It cannot
    change after creation. Omit it for <data plane ID>.<LangSmith BYOC zone>.
    """

    image_registry: GcpDataPlaneCreateRequestImageRegistry
    """
    ImageRegistry is an Artifact Registry Docker repository in gcp_project_id that
    LangSmith copies its images into, for the data plane to pull them from. The
    customer creates it. With byoiam_enabled, the customer also creates the
    langsmith-image-mirror service account and gives it
    roles/artifactregistry.writer on the repository; otherwise LangSmith grants
    that. LangSmith never deletes images from it. Until a rollout first copies the
    images, the data plane pulls them from LangSmith's registry. Omit it to always
    pull from LangSmith's registry.
    """

    mtu_bytes: int
    """
    MTUBytes is the VPC network's MTU, 1300 to 8896, for example 1440 to match a
    peered network or interconnect. Defaults to GCP's 1460.
    """

    public_load_balancer: bool
    """PublicLoadBalancer makes the load balancer internet-facing.

    Defaults to false. When true on AWS with byovpc, public_subnet_ids is required.
    """

    sandboxes_enabled: bool
    """Deploy LangSmith sandboxes in the data plane. Defaults to false."""


class GcpDataPlaneCreateRequestImageRegistry(TypedDict, total=False):
    """
    ImageRegistry is an Artifact Registry Docker repository in gcp_project_id
    that LangSmith copies its images into, for the data plane to pull them
    from. The customer creates it. With byoiam_enabled, the customer also
    creates the langsmith-image-mirror service account and gives it
    roles/artifactregistry.writer on the repository; otherwise LangSmith
    grants that. LangSmith never deletes images from it. Until a rollout
    first copies the images, the data plane pulls them from LangSmith's
    registry. Omit it to always pull from LangSmith's registry.
    """

    location: Required[str]
    """Location is the repository's location, such as us-central1."""

    repository_id: Required[str]
    """
    RepositoryID is the repository's ID: 1 to 63 lowercase letters, digits or
    hyphens, starting with a letter and ending with a letter or digit.
    """


DataPlaneCreateParams: TypeAlias = Union[
    AwsDataPlaneCreateRequest, AzureDataPlaneCreateRequest, GcpDataPlaneCreateRequest
]
