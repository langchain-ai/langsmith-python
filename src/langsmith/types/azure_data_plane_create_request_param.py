# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal, Required, TypedDict

__all__ = ["AzureDataPlaneCreateRequestParam", "AdditionalTag", "Byoiam"]


class AdditionalTag(TypedDict, total=False):
    key: Required[str]

    value: str


class Byoiam(TypedDict, total=False):
    """
    Use customer-managed identities created by the LangSmith BYOC Terraform
    module with byo_iam = true. LangSmith then needs no User Access
    Administrator assignment on the resource group.
    """

    is_enabled: bool
    """True when the customer created the data plane IAM resources."""


class AzureDataPlaneCreateRequestParam(TypedDict, total=False):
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

    additional_tags: Iterable[AdditionalTag]
    """
    AdditionalTags are added to every Azure resource that LangSmith creates. Azure
    allows only 15 tags on DNS resources, so the limit is 14 plus the managed_by
    system tag.
    """

    byoiam: Byoiam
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
