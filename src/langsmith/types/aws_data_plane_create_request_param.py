# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Iterable
from typing_extensions import Literal, Required, TypedDict

from .._types import SequenceNotStr

__all__ = [
    "AwsDataPlaneCreateRequestParam",
    "AdditionalTag",
    "Byoiam",
    "ByoiamResourceNames",
    "Byovpc",
    "CustomDomain",
    "CustomerManagedKeys",
    "Ingress",
]


class AdditionalTag(TypedDict, total=False):
    key: Required[str]

    value: str


class ByoiamResourceNames(TypedDict, total=False):
    """Custom names of the customer-managed IAM resources. Requires is_enabled."""

    karpenter_instance_profile_name: str
    """Name of the Karpenter node instance profile.

    Supply the module's karpenter_instance_profile_name output.
    """

    role_names: Dict[str, str]
    """Role names keyed by role, such as eks-cluster-role.

    Supply the module's role_names output.
    """


class Byoiam(TypedDict, total=False):
    """
    BYOIAM uses IAM roles from the LangSmith BYOIAM Terraform module instead of roles that LangSmith creates. Off by default.
    """

    is_enabled: bool
    """
    Use customer-managed IAM roles created by the LangSmith BYOIAM Terraform module.
    """

    resource_names: ByoiamResourceNames
    """Custom names of the customer-managed IAM resources. Requires is_enabled."""


class Byovpc(TypedDict, total=False):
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


class CustomDomain(TypedDict, total=False):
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


class CustomerManagedKeys(TypedDict, total=False):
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


class Ingress(TypedDict, total=False):
    """Ingress restricts inbound access to the data plane load balancer."""

    allowed_source_cidrs: SequenceNotStr[str]
    """IPv4 CIDR blocks allowed to reach the data plane load balancer on port 443.

    Empty allows all sources. On AWS, a private load balancer also always allows the
    data plane VPC CIDR. On GCP, the load balancer also always allows the cluster's
    node and pod CIDRs.
    """


class AwsDataPlaneCreateRequestParam(TypedDict, total=False):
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

    additional_tags: Iterable[AdditionalTag]
    """AdditionalTags go on every AWS resource that LangSmith creates.

    At most 40, with unique case-insensitive keys. Reserved keys such as Name,
    managed_by and aws:\\** are refused.
    """

    byoiam: Byoiam
    """
    BYOIAM uses IAM roles from the LangSmith BYOIAM Terraform module instead of
    roles that LangSmith creates. Off by default.
    """

    byovpc: Byovpc
    """BYOVPC deploys into an existing customer VPC instead of creating one.

    vpc_cidr must then be omitted.
    """

    custom_domain: CustomDomain
    """CustomDomain serves the data plane at a customer hostname.

    It cannot change after creation.
    """

    customer_managed_keys: CustomerManagedKeys
    """CustomerManagedKeys encrypts data plane storage with customer-managed KMS keys."""

    eks_api_privatelink_disabled: bool
    """
    Use a public EKS API endpoint restricted to LangSmith control-plane egress IPs
    instead of creating a managed PrivateLink endpoint service. Defaults to false.
    """

    ingress: Ingress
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
