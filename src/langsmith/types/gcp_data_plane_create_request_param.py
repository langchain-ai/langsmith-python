# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["GcpDataPlaneCreateRequestParam", "ImageRegistry"]


class ImageRegistry(TypedDict, total=False):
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


class GcpDataPlaneCreateRequestParam(TypedDict, total=False):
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

    image_registry: ImageRegistry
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
