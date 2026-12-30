# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal, overload

from ..types import data_plane_list_params, data_plane_create_params, data_plane_update_params
from .._httpx import httpx
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import path_template, required_args, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.data_plane import DataPlane
from ..types.data_plane_list_response import DataPlaneListResponse

__all__ = ["DataPlanesResource", "AsyncDataPlanesResource"]


class DataPlanesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> DataPlanesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return DataPlanesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DataPlanesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return DataPlanesResourceWithStreamingResponse(self)

    @overload
    def create(
        self,
        *,
        name: str,
        region: str,
        role_arn: str,
        additional_tags: Iterable[data_plane_create_params.AwsDataPlaneCreateRequestAdditionalTag] | Omit = omit,
        byoiam: data_plane_create_params.AwsDataPlaneCreateRequestByoiam | Omit = omit,
        byovpc: data_plane_create_params.AwsDataPlaneCreateRequestByovpc | Omit = omit,
        custom_domain: data_plane_create_params.AwsDataPlaneCreateRequestCustomDomain | Omit = omit,
        customer_managed_keys: data_plane_create_params.AwsDataPlaneCreateRequestCustomerManagedKeys | Omit = omit,
        eks_api_privatelink_disabled: bool | Omit = omit,
        ingress: data_plane_create_params.AwsDataPlaneCreateRequestIngress | Omit = omit,
        is_sandboxes_enabled: bool | Omit = omit,
        load_balancer_type: Literal["NLB", "ALB"] | Omit = omit,
        public_load_balancer: bool | Omit = omit,
        tier: Literal["PROD", "DEV"] | Omit = omit,
        trace_storage: Literal["CLICKHOUSE", "SMITHDB"] | Omit = omit,
        vpc_cidr: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DataPlane:
        """Creates a new data plane object.

        Persists the rendered data plane spec, and
        returns 202 with the data plane in status=requested. Requires BYOC enabled org
        and org admin. The cloud of the control plane selects the AWS, the Azure, or the
        GCP request. For AWS, the control plane uses the organization's assigned
        external ID to assume the AWS role. Configure that ID in the role's trust policy
        before creating a data plane. For Azure, the control plane uses the Entra tenant
        and the resource group in the request. For GCP, the control plane impersonates
        the provisioner service account in the request. That service account must be in
        the request's project, and its description must be the organization's assigned
        external ID.

        Args:
          name: Name is 1 to 24 lowercase letters, digits or hyphens, starting and ending with a
              letter or digit, not starting with internal, and unique in the organization. On
              GCP: at most 21 characters, starting with a letter.

          region: Region must be a region that this control plane allows. On AWS it needs at least
              2 availability zones.

          role_arn: RoleARN is the customer IAM role that LangSmith assumes to create the data
              plane: arn:aws:iam::<account ID>:role/<name>.

          additional_tags: AdditionalTags go on every AWS resource that LangSmith creates. At most 40, with
              unique case-insensitive keys. Reserved keys such as Name, managed_by and aws:\\**
              are refused.

          byoiam: BYOIAM uses IAM roles from the LangSmith BYOIAM Terraform module instead of
              roles that LangSmith creates. Off by default.

          byovpc: BYOVPC deploys into an existing customer VPC instead of creating one. vpc_cidr
              must then be omitted.

          custom_domain: CustomDomain serves the data plane at a customer hostname. It cannot change
              after creation.

          customer_managed_keys: CustomerManagedKeys encrypts data plane storage with customer-managed KMS keys.

          eks_api_privatelink_disabled: Use a public EKS API endpoint restricted to LangSmith control-plane egress IPs
              instead of creating a managed PrivateLink endpoint service. Defaults to false.

          ingress: Ingress restricts inbound access to the data plane load balancer.

          is_sandboxes_enabled: SandboxesEnabled turns on sandboxes when the data plane is created. Defaults to
              false.

          load_balancer_type: LoadBalancerType is NLB (default) or ALB. Choose ALB to attach your own AWS WAF
              web ACL.

          public_load_balancer: PublicLoadBalancer makes the load balancer internet-facing. Defaults to false.
              When true on AWS with byovpc, public_subnet_ids is required.

          tier: Tier selects the initial size and availability of the data plane. DEV is smaller
              and not highly available. Defaults to PROD. The tier applies only at creation
              and is not returned when the data plane is read.

          trace_storage: TraceStorage selects the run and trace store. Defaults to SMITHDB.

          vpc_cidr: VPCCIDR is the IPv4 range of the network that LangSmith creates: a /16 to /18
              inside 10.0.0.0/8, 172.16.0.0/12 or 192.168.0.0/16. Required, except on AWS with
              byovpc, where it must be omitted. On GCP a /18 must not overlap 192.168.0.0/18.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def create(
        self,
        *,
        azure_entra_tenant_id: str,
        name: str,
        region: str,
        resource_group_id: str,
        vpc_cidr: str,
        additional_tags: Iterable[data_plane_create_params.AzureDataPlaneCreateRequestAdditionalTag] | Omit = omit,
        byoiam: data_plane_create_params.AzureDataPlaneCreateRequestByoiam | Omit = omit,
        custom_hostname: str | Omit = omit,
        private_link: bool | Omit = omit,
        public_load_balancer: bool | Omit = omit,
        sandboxes_enabled: bool | Omit = omit,
        tier: Literal["PROD", "DEV"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DataPlane:
        """Creates a new data plane object.

        Persists the rendered data plane spec, and
        returns 202 with the data plane in status=requested. Requires BYOC enabled org
        and org admin. The cloud of the control plane selects the AWS, the Azure, or the
        GCP request. For AWS, the control plane uses the organization's assigned
        external ID to assume the AWS role. Configure that ID in the role's trust policy
        before creating a data plane. For Azure, the control plane uses the Entra tenant
        and the resource group in the request. For GCP, the control plane impersonates
        the provisioner service account in the request. That service account must be in
        the request's project, and its description must be the organization's assigned
        external ID.

        Args:
          azure_entra_tenant_id: EntraTenantID is the Microsoft Entra tenant of the resource group.

          name: Name is 1 to 24 lowercase letters, digits or hyphens, starting and ending with a
              letter or digit, not starting with internal, and unique in the organization. On
              GCP: at most 21 characters, starting with a letter.

          region: Region must be a region that this control plane allows. On AWS it needs at least
              2 availability zones.

          resource_group_id: ResourceGroupID is /subscriptions/<subscription ID>/resourceGroups/<name>: the
              group that the LangSmith BYOC Terraform module created for this data plane. It
              must contain only the data plane Key Vault. LangSmith deletes the group when the
              data plane is deleted.

          vpc_cidr: VPCCIDR is the IPv4 range of the network that LangSmith creates: a /16 to /18
              inside 10.0.0.0/8, 172.16.0.0/12 or 192.168.0.0/16. Required, except on AWS with
              byovpc, where it must be omitted. On GCP a /18 must not overlap 192.168.0.0/18.

          additional_tags: AdditionalTags are added to every Azure resource that LangSmith creates. Azure
              allows only 15 tags on DNS resources, so the limit is 14 plus the managed_by
              system tag.

          byoiam: Use customer-managed identities created by the LangSmith BYOC Terraform module
              with byo_iam = true. LangSmith then needs no User Access Administrator
              assignment on the resource group.

          custom_hostname: CustomHostname is the data plane hostname, such as langsmith.example.com. Write
              the certificate chain and the unencrypted PKCS#8 key as one PEM secret,
              langsmith-tls, in the data plane Key Vault. Point the hostname and \\**.hostname
              at the ingress address. LangSmith makes no DNS records and no certificates for
              it. It cannot change after creation. Omit it for
              <data plane ID>.<LangSmith BYOC zone>.

          private_link: PrivateLink adds an Azure Private Link Service, so private endpoints in other
              VNets reach the data plane without peering. Requires a private load balancer.
              Defaults to false.

          public_load_balancer: PublicLoadBalancer makes the load balancer internet-facing. Defaults to false.
              When true on AWS with byovpc, public_subnet_ids is required.

          sandboxes_enabled: SandboxesEnabled deploys LangSmith sandboxes in the data plane. Defaults to
              false: an idle sandbox host is one node that runs all the time.

          tier: Tier selects the initial size and availability of the data plane. PROD adds a
              zone-redundant PostgreSQL standby where the region supports it. DEV is smaller
              and not highly available. Defaults to PROD. The tier applies only at creation
              and is not returned when the data plane is read.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def create(
        self,
        *,
        gcp_project_id: str,
        name: str,
        provisioner_service_account: str,
        region: str,
        vpc_cidr: str,
        byoiam_enabled: bool | Omit = omit,
        certificate_secret_id: str | Omit = omit,
        custom_hostname: str | Omit = omit,
        image_registry: data_plane_create_params.GcpDataPlaneCreateRequestImageRegistry | Omit = omit,
        mtu_bytes: int | Omit = omit,
        public_load_balancer: bool | Omit = omit,
        sandboxes_enabled: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DataPlane:
        """Creates a new data plane object.

        Persists the rendered data plane spec, and
        returns 202 with the data plane in status=requested. Requires BYOC enabled org
        and org admin. The cloud of the control plane selects the AWS, the Azure, or the
        GCP request. For AWS, the control plane uses the organization's assigned
        external ID to assume the AWS role. Configure that ID in the role's trust policy
        before creating a data plane. For Azure, the control plane uses the Entra tenant
        and the resource group in the request. For GCP, the control plane impersonates
        the provisioner service account in the request. That service account must be in
        the request's project, and its description must be the organization's assigned
        external ID.

        Args:
          gcp_project_id: ProjectID is the customer project that hosts the data plane.

          name: Name is 1 to 24 lowercase letters, digits or hyphens, starting and ending with a
              letter or digit, not starting with internal, and unique in the organization. On
              GCP: at most 21 characters, starting with a letter.

          provisioner_service_account: ProvisionerServiceAccount is the customer service account that the control plane
              impersonates to create the data plane resources. It must be in the project, and
              its description must be the organization's external ID.

          region: Region must be a region that this control plane allows. On AWS it needs at least
              2 availability zones.

          vpc_cidr: VPCCIDR is the IPv4 range of the network that LangSmith creates: a /16 to /18
              inside 10.0.0.0/8, 172.16.0.0/12 or 192.168.0.0/16. Required, except on AWS with
              byovpc, where it must be omitted. On GCP a /18 must not overlap 192.168.0.0/18.

          byoiam_enabled: Use customer-managed service accounts created by the LangSmith GCP BYOC
              Terraform module with byo_iam = true.

          certificate_secret_id: CertificateSecretID is a Secret Manager secret in gcp_project_id, whose ID
              starts with ls- and is at most 100 characters, with the customer's certificate
              for custom_hostname and \\**.custom_hostname: the certificate chain and the
              unencrypted private key as one PEM. The data plane reads its latest version
              every hour, so the customer renews it by adding a version. The data plane does
              not wait for it. Required with custom_hostname. It cannot change after creation.

          custom_hostname: CustomHostname is the data plane hostname, such as langsmith.example.com.
              Requires certificate_secret_id. The data plane lists the DNS records to add: the
              hostname, and \\**.hostname for scale-to-zero deployments, to the ingress address.
              LangSmith makes no public DNS records and no certificate for it. It cannot
              change after creation. Omit it for <data plane ID>.<LangSmith BYOC zone>.

          image_registry: ImageRegistry is an Artifact Registry Docker repository in gcp_project_id that
              LangSmith copies its images into, for the data plane to pull them from. The
              customer creates it. With byoiam_enabled, the customer also creates the
              langsmith-image-mirror service account and gives it
              roles/artifactregistry.writer on the repository; otherwise LangSmith grants
              that. LangSmith never deletes images from it. Until a rollout first copies the
              images, the data plane pulls them from LangSmith's registry. Omit it to always
              pull from LangSmith's registry.

          mtu_bytes: MTUBytes is the VPC network's MTU, 1300 to 8896, for example 1440 to match a
              peered network or interconnect. Defaults to GCP's 1460.

          public_load_balancer: PublicLoadBalancer makes the load balancer internet-facing. Defaults to false.
              When true on AWS with byovpc, public_subnet_ids is required.

          sandboxes_enabled: Deploy LangSmith sandboxes in the data plane. Defaults to false.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(
        ["name", "region", "role_arn"],
        ["azure_entra_tenant_id", "name", "region", "resource_group_id", "vpc_cidr"],
        ["gcp_project_id", "name", "provisioner_service_account", "region", "vpc_cidr"],
    )
    def create(
        self,
        *,
        name: str,
        region: str,
        role_arn: str | Omit = omit,
        additional_tags: Iterable[data_plane_create_params.AwsDataPlaneCreateRequestAdditionalTag]
        | Iterable[data_plane_create_params.AzureDataPlaneCreateRequestAdditionalTag]
        | Omit = omit,
        byoiam: data_plane_create_params.AwsDataPlaneCreateRequestByoiam
        | data_plane_create_params.AzureDataPlaneCreateRequestByoiam
        | Omit = omit,
        byovpc: data_plane_create_params.AwsDataPlaneCreateRequestByovpc | Omit = omit,
        custom_domain: data_plane_create_params.AwsDataPlaneCreateRequestCustomDomain | Omit = omit,
        customer_managed_keys: data_plane_create_params.AwsDataPlaneCreateRequestCustomerManagedKeys | Omit = omit,
        eks_api_privatelink_disabled: bool | Omit = omit,
        ingress: data_plane_create_params.AwsDataPlaneCreateRequestIngress | Omit = omit,
        is_sandboxes_enabled: bool | Omit = omit,
        load_balancer_type: Literal["NLB", "ALB"] | Omit = omit,
        public_load_balancer: bool | Omit = omit,
        tier: Literal["PROD", "DEV"] | Omit = omit,
        trace_storage: Literal["CLICKHOUSE", "SMITHDB"] | Omit = omit,
        vpc_cidr: str | Omit = omit,
        azure_entra_tenant_id: str | Omit = omit,
        resource_group_id: str | Omit = omit,
        custom_hostname: str | Omit = omit,
        private_link: bool | Omit = omit,
        sandboxes_enabled: bool | Omit = omit,
        gcp_project_id: str | Omit = omit,
        provisioner_service_account: str | Omit = omit,
        byoiam_enabled: bool | Omit = omit,
        certificate_secret_id: str | Omit = omit,
        image_registry: data_plane_create_params.GcpDataPlaneCreateRequestImageRegistry | Omit = omit,
        mtu_bytes: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DataPlane:
        return self._post(
            "/orgs/current/data-planes",
            body=maybe_transform(
                {
                    "name": name,
                    "region": region,
                    "role_arn": role_arn,
                    "additional_tags": additional_tags,
                    "byoiam": byoiam,
                    "byovpc": byovpc,
                    "custom_domain": custom_domain,
                    "customer_managed_keys": customer_managed_keys,
                    "eks_api_privatelink_disabled": eks_api_privatelink_disabled,
                    "ingress": ingress,
                    "is_sandboxes_enabled": is_sandboxes_enabled,
                    "load_balancer_type": load_balancer_type,
                    "public_load_balancer": public_load_balancer,
                    "tier": tier,
                    "trace_storage": trace_storage,
                    "vpc_cidr": vpc_cidr,
                    "azure_entra_tenant_id": azure_entra_tenant_id,
                    "resource_group_id": resource_group_id,
                    "custom_hostname": custom_hostname,
                    "private_link": private_link,
                    "sandboxes_enabled": sandboxes_enabled,
                    "gcp_project_id": gcp_project_id,
                    "provisioner_service_account": provisioner_service_account,
                    "byoiam_enabled": byoiam_enabled,
                    "certificate_secret_id": certificate_secret_id,
                    "image_registry": image_registry,
                    "mtu_bytes": mtu_bytes,
                },
                data_plane_create_params.DataPlaneCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DataPlane,
        )

    def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DataPlane:
        """
        Returns a data plane and its saved provisioning settings in any lifecycle state.
        Requires BYOC and organization:infrastructure:read.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/orgs/current/data-planes/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DataPlane,
        )

    def update(
        self,
        id: str,
        *,
        firewall: data_plane_update_params.Firewall | Omit = omit,
        fleet_oidc: data_plane_update_params.FleetOidc | Omit = omit,
        ingress: data_plane_update_params.Ingress | Omit = omit,
        maintenance_window: str | Omit = omit,
        sandbox_hosts: data_plane_update_params.SandboxHosts | Omit = omit,
        ttl: data_plane_update_params.Ttl | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DataPlane:
        """
        Update specific settings for a data plane owned by the caller's organization.

        Args:
          firewall: Firewall changes the outbound firewall. AWS only; fails when the firewall is
              disabled. Omitted fields keep their value.

          fleet_oidc: FleetOIDC changes the Fleet OIDC authentication settings. Not supported for GCP
              data planes. Omitted fields keep their value.

          ingress: Ingress is supported for AWS and GCP data planes. Ingress replaces the current
              allowed source CIDR list.

          maintenance_window: MaintenanceWindow is a weekly UTC window such as sun:02:00-sun:04:00, starting
              on the hour. It lasts 2 hours on AWS and GCP, or 4 hours on Azure.

          sandbox_hosts: SandboxHosts changes the sandbox host pool size. AWS only; fails when sandboxes
              are off. Omitted fields keep their value.

          ttl: TTL changes blob retention. Not supported for GCP data planes. Omitted fields
              keep their value.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._patch(
            path_template("/orgs/current/data-planes/{id}", id=id),
            body=maybe_transform(
                {
                    "firewall": firewall,
                    "fleet_oidc": fleet_oidc,
                    "ingress": ingress,
                    "maintenance_window": maintenance_window,
                    "sandbox_hosts": sandbox_hosts,
                    "ttl": ttl,
                },
                data_plane_update_params.DataPlaneUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DataPlane,
        )

    def list(
        self,
        *,
        view: Literal["FULL", "SUMMARY"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DataPlaneListResponse:
        """
        Returns up to 50 data planes owned by the caller's organization across all
        lifecycle states. Sorted by status priority (active first), then newest first.
        Requires BYOC to be enabled for the org. Omit view or use view=FULL for the full
        response (requires organization:infrastructure:read). view=SUMMARY returns only
        id, name, api_url, status, and workspaces and requires organization:read or
        organization:infrastructure:read. Without infrastructure read, workspace
        references are limited to the caller's memberships.

        Args:
          view: Response view. Specify once; omit for the full resource.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/orgs/current/data-planes",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"view": view}, data_plane_list_params.DataPlaneListParams),
            ),
            cast_to=DataPlaneListResponse,
        )

    def delete(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DataPlane:
        """
        Verifies that the stored customer AWS role has delete permissions, that the
        stored Azure subscription is reachable, or that the stored GCP provisioner
        service account can be impersonated. Then removes linked workspaces and starts
        asynchronous deprovisioning for an active or provisioning_failed data plane
        owned by the caller's organization. Azure and GCP data planes can also be
        deleted while provisioning. Requires BYOC to be enabled for the org and
        organization:infrastructure:manage.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._delete(
            path_template("/orgs/current/data-planes/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DataPlane,
        )


class AsyncDataPlanesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncDataPlanesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#accessing-raw-response-data-eg-headers
        """
        return AsyncDataPlanesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDataPlanesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/langchain-ai/langsmith-python#with_streaming_response
        """
        return AsyncDataPlanesResourceWithStreamingResponse(self)

    @overload
    async def create(
        self,
        *,
        name: str,
        region: str,
        role_arn: str,
        additional_tags: Iterable[data_plane_create_params.AwsDataPlaneCreateRequestAdditionalTag] | Omit = omit,
        byoiam: data_plane_create_params.AwsDataPlaneCreateRequestByoiam | Omit = omit,
        byovpc: data_plane_create_params.AwsDataPlaneCreateRequestByovpc | Omit = omit,
        custom_domain: data_plane_create_params.AwsDataPlaneCreateRequestCustomDomain | Omit = omit,
        customer_managed_keys: data_plane_create_params.AwsDataPlaneCreateRequestCustomerManagedKeys | Omit = omit,
        eks_api_privatelink_disabled: bool | Omit = omit,
        ingress: data_plane_create_params.AwsDataPlaneCreateRequestIngress | Omit = omit,
        is_sandboxes_enabled: bool | Omit = omit,
        load_balancer_type: Literal["NLB", "ALB"] | Omit = omit,
        public_load_balancer: bool | Omit = omit,
        tier: Literal["PROD", "DEV"] | Omit = omit,
        trace_storage: Literal["CLICKHOUSE", "SMITHDB"] | Omit = omit,
        vpc_cidr: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DataPlane:
        """Creates a new data plane object.

        Persists the rendered data plane spec, and
        returns 202 with the data plane in status=requested. Requires BYOC enabled org
        and org admin. The cloud of the control plane selects the AWS, the Azure, or the
        GCP request. For AWS, the control plane uses the organization's assigned
        external ID to assume the AWS role. Configure that ID in the role's trust policy
        before creating a data plane. For Azure, the control plane uses the Entra tenant
        and the resource group in the request. For GCP, the control plane impersonates
        the provisioner service account in the request. That service account must be in
        the request's project, and its description must be the organization's assigned
        external ID.

        Args:
          name: Name is 1 to 24 lowercase letters, digits or hyphens, starting and ending with a
              letter or digit, not starting with internal, and unique in the organization. On
              GCP: at most 21 characters, starting with a letter.

          region: Region must be a region that this control plane allows. On AWS it needs at least
              2 availability zones.

          role_arn: RoleARN is the customer IAM role that LangSmith assumes to create the data
              plane: arn:aws:iam::<account ID>:role/<name>.

          additional_tags: AdditionalTags go on every AWS resource that LangSmith creates. At most 40, with
              unique case-insensitive keys. Reserved keys such as Name, managed_by and aws:\\**
              are refused.

          byoiam: BYOIAM uses IAM roles from the LangSmith BYOIAM Terraform module instead of
              roles that LangSmith creates. Off by default.

          byovpc: BYOVPC deploys into an existing customer VPC instead of creating one. vpc_cidr
              must then be omitted.

          custom_domain: CustomDomain serves the data plane at a customer hostname. It cannot change
              after creation.

          customer_managed_keys: CustomerManagedKeys encrypts data plane storage with customer-managed KMS keys.

          eks_api_privatelink_disabled: Use a public EKS API endpoint restricted to LangSmith control-plane egress IPs
              instead of creating a managed PrivateLink endpoint service. Defaults to false.

          ingress: Ingress restricts inbound access to the data plane load balancer.

          is_sandboxes_enabled: SandboxesEnabled turns on sandboxes when the data plane is created. Defaults to
              false.

          load_balancer_type: LoadBalancerType is NLB (default) or ALB. Choose ALB to attach your own AWS WAF
              web ACL.

          public_load_balancer: PublicLoadBalancer makes the load balancer internet-facing. Defaults to false.
              When true on AWS with byovpc, public_subnet_ids is required.

          tier: Tier selects the initial size and availability of the data plane. DEV is smaller
              and not highly available. Defaults to PROD. The tier applies only at creation
              and is not returned when the data plane is read.

          trace_storage: TraceStorage selects the run and trace store. Defaults to SMITHDB.

          vpc_cidr: VPCCIDR is the IPv4 range of the network that LangSmith creates: a /16 to /18
              inside 10.0.0.0/8, 172.16.0.0/12 or 192.168.0.0/16. Required, except on AWS with
              byovpc, where it must be omitted. On GCP a /18 must not overlap 192.168.0.0/18.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def create(
        self,
        *,
        azure_entra_tenant_id: str,
        name: str,
        region: str,
        resource_group_id: str,
        vpc_cidr: str,
        additional_tags: Iterable[data_plane_create_params.AzureDataPlaneCreateRequestAdditionalTag] | Omit = omit,
        byoiam: data_plane_create_params.AzureDataPlaneCreateRequestByoiam | Omit = omit,
        custom_hostname: str | Omit = omit,
        private_link: bool | Omit = omit,
        public_load_balancer: bool | Omit = omit,
        sandboxes_enabled: bool | Omit = omit,
        tier: Literal["PROD", "DEV"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DataPlane:
        """Creates a new data plane object.

        Persists the rendered data plane spec, and
        returns 202 with the data plane in status=requested. Requires BYOC enabled org
        and org admin. The cloud of the control plane selects the AWS, the Azure, or the
        GCP request. For AWS, the control plane uses the organization's assigned
        external ID to assume the AWS role. Configure that ID in the role's trust policy
        before creating a data plane. For Azure, the control plane uses the Entra tenant
        and the resource group in the request. For GCP, the control plane impersonates
        the provisioner service account in the request. That service account must be in
        the request's project, and its description must be the organization's assigned
        external ID.

        Args:
          azure_entra_tenant_id: EntraTenantID is the Microsoft Entra tenant of the resource group.

          name: Name is 1 to 24 lowercase letters, digits or hyphens, starting and ending with a
              letter or digit, not starting with internal, and unique in the organization. On
              GCP: at most 21 characters, starting with a letter.

          region: Region must be a region that this control plane allows. On AWS it needs at least
              2 availability zones.

          resource_group_id: ResourceGroupID is /subscriptions/<subscription ID>/resourceGroups/<name>: the
              group that the LangSmith BYOC Terraform module created for this data plane. It
              must contain only the data plane Key Vault. LangSmith deletes the group when the
              data plane is deleted.

          vpc_cidr: VPCCIDR is the IPv4 range of the network that LangSmith creates: a /16 to /18
              inside 10.0.0.0/8, 172.16.0.0/12 or 192.168.0.0/16. Required, except on AWS with
              byovpc, where it must be omitted. On GCP a /18 must not overlap 192.168.0.0/18.

          additional_tags: AdditionalTags are added to every Azure resource that LangSmith creates. Azure
              allows only 15 tags on DNS resources, so the limit is 14 plus the managed_by
              system tag.

          byoiam: Use customer-managed identities created by the LangSmith BYOC Terraform module
              with byo_iam = true. LangSmith then needs no User Access Administrator
              assignment on the resource group.

          custom_hostname: CustomHostname is the data plane hostname, such as langsmith.example.com. Write
              the certificate chain and the unencrypted PKCS#8 key as one PEM secret,
              langsmith-tls, in the data plane Key Vault. Point the hostname and \\**.hostname
              at the ingress address. LangSmith makes no DNS records and no certificates for
              it. It cannot change after creation. Omit it for
              <data plane ID>.<LangSmith BYOC zone>.

          private_link: PrivateLink adds an Azure Private Link Service, so private endpoints in other
              VNets reach the data plane without peering. Requires a private load balancer.
              Defaults to false.

          public_load_balancer: PublicLoadBalancer makes the load balancer internet-facing. Defaults to false.
              When true on AWS with byovpc, public_subnet_ids is required.

          sandboxes_enabled: SandboxesEnabled deploys LangSmith sandboxes in the data plane. Defaults to
              false: an idle sandbox host is one node that runs all the time.

          tier: Tier selects the initial size and availability of the data plane. PROD adds a
              zone-redundant PostgreSQL standby where the region supports it. DEV is smaller
              and not highly available. Defaults to PROD. The tier applies only at creation
              and is not returned when the data plane is read.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def create(
        self,
        *,
        gcp_project_id: str,
        name: str,
        provisioner_service_account: str,
        region: str,
        vpc_cidr: str,
        byoiam_enabled: bool | Omit = omit,
        certificate_secret_id: str | Omit = omit,
        custom_hostname: str | Omit = omit,
        image_registry: data_plane_create_params.GcpDataPlaneCreateRequestImageRegistry | Omit = omit,
        mtu_bytes: int | Omit = omit,
        public_load_balancer: bool | Omit = omit,
        sandboxes_enabled: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DataPlane:
        """Creates a new data plane object.

        Persists the rendered data plane spec, and
        returns 202 with the data plane in status=requested. Requires BYOC enabled org
        and org admin. The cloud of the control plane selects the AWS, the Azure, or the
        GCP request. For AWS, the control plane uses the organization's assigned
        external ID to assume the AWS role. Configure that ID in the role's trust policy
        before creating a data plane. For Azure, the control plane uses the Entra tenant
        and the resource group in the request. For GCP, the control plane impersonates
        the provisioner service account in the request. That service account must be in
        the request's project, and its description must be the organization's assigned
        external ID.

        Args:
          gcp_project_id: ProjectID is the customer project that hosts the data plane.

          name: Name is 1 to 24 lowercase letters, digits or hyphens, starting and ending with a
              letter or digit, not starting with internal, and unique in the organization. On
              GCP: at most 21 characters, starting with a letter.

          provisioner_service_account: ProvisionerServiceAccount is the customer service account that the control plane
              impersonates to create the data plane resources. It must be in the project, and
              its description must be the organization's external ID.

          region: Region must be a region that this control plane allows. On AWS it needs at least
              2 availability zones.

          vpc_cidr: VPCCIDR is the IPv4 range of the network that LangSmith creates: a /16 to /18
              inside 10.0.0.0/8, 172.16.0.0/12 or 192.168.0.0/16. Required, except on AWS with
              byovpc, where it must be omitted. On GCP a /18 must not overlap 192.168.0.0/18.

          byoiam_enabled: Use customer-managed service accounts created by the LangSmith GCP BYOC
              Terraform module with byo_iam = true.

          certificate_secret_id: CertificateSecretID is a Secret Manager secret in gcp_project_id, whose ID
              starts with ls- and is at most 100 characters, with the customer's certificate
              for custom_hostname and \\**.custom_hostname: the certificate chain and the
              unencrypted private key as one PEM. The data plane reads its latest version
              every hour, so the customer renews it by adding a version. The data plane does
              not wait for it. Required with custom_hostname. It cannot change after creation.

          custom_hostname: CustomHostname is the data plane hostname, such as langsmith.example.com.
              Requires certificate_secret_id. The data plane lists the DNS records to add: the
              hostname, and \\**.hostname for scale-to-zero deployments, to the ingress address.
              LangSmith makes no public DNS records and no certificate for it. It cannot
              change after creation. Omit it for <data plane ID>.<LangSmith BYOC zone>.

          image_registry: ImageRegistry is an Artifact Registry Docker repository in gcp_project_id that
              LangSmith copies its images into, for the data plane to pull them from. The
              customer creates it. With byoiam_enabled, the customer also creates the
              langsmith-image-mirror service account and gives it
              roles/artifactregistry.writer on the repository; otherwise LangSmith grants
              that. LangSmith never deletes images from it. Until a rollout first copies the
              images, the data plane pulls them from LangSmith's registry. Omit it to always
              pull from LangSmith's registry.

          mtu_bytes: MTUBytes is the VPC network's MTU, 1300 to 8896, for example 1440 to match a
              peered network or interconnect. Defaults to GCP's 1460.

          public_load_balancer: PublicLoadBalancer makes the load balancer internet-facing. Defaults to false.
              When true on AWS with byovpc, public_subnet_ids is required.

          sandboxes_enabled: Deploy LangSmith sandboxes in the data plane. Defaults to false.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(
        ["name", "region", "role_arn"],
        ["azure_entra_tenant_id", "name", "region", "resource_group_id", "vpc_cidr"],
        ["gcp_project_id", "name", "provisioner_service_account", "region", "vpc_cidr"],
    )
    async def create(
        self,
        *,
        name: str,
        region: str,
        role_arn: str | Omit = omit,
        additional_tags: Iterable[data_plane_create_params.AwsDataPlaneCreateRequestAdditionalTag]
        | Iterable[data_plane_create_params.AzureDataPlaneCreateRequestAdditionalTag]
        | Omit = omit,
        byoiam: data_plane_create_params.AwsDataPlaneCreateRequestByoiam
        | data_plane_create_params.AzureDataPlaneCreateRequestByoiam
        | Omit = omit,
        byovpc: data_plane_create_params.AwsDataPlaneCreateRequestByovpc | Omit = omit,
        custom_domain: data_plane_create_params.AwsDataPlaneCreateRequestCustomDomain | Omit = omit,
        customer_managed_keys: data_plane_create_params.AwsDataPlaneCreateRequestCustomerManagedKeys | Omit = omit,
        eks_api_privatelink_disabled: bool | Omit = omit,
        ingress: data_plane_create_params.AwsDataPlaneCreateRequestIngress | Omit = omit,
        is_sandboxes_enabled: bool | Omit = omit,
        load_balancer_type: Literal["NLB", "ALB"] | Omit = omit,
        public_load_balancer: bool | Omit = omit,
        tier: Literal["PROD", "DEV"] | Omit = omit,
        trace_storage: Literal["CLICKHOUSE", "SMITHDB"] | Omit = omit,
        vpc_cidr: str | Omit = omit,
        azure_entra_tenant_id: str | Omit = omit,
        resource_group_id: str | Omit = omit,
        custom_hostname: str | Omit = omit,
        private_link: bool | Omit = omit,
        sandboxes_enabled: bool | Omit = omit,
        gcp_project_id: str | Omit = omit,
        provisioner_service_account: str | Omit = omit,
        byoiam_enabled: bool | Omit = omit,
        certificate_secret_id: str | Omit = omit,
        image_registry: data_plane_create_params.GcpDataPlaneCreateRequestImageRegistry | Omit = omit,
        mtu_bytes: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DataPlane:
        return await self._post(
            "/orgs/current/data-planes",
            body=await async_maybe_transform(
                {
                    "name": name,
                    "region": region,
                    "role_arn": role_arn,
                    "additional_tags": additional_tags,
                    "byoiam": byoiam,
                    "byovpc": byovpc,
                    "custom_domain": custom_domain,
                    "customer_managed_keys": customer_managed_keys,
                    "eks_api_privatelink_disabled": eks_api_privatelink_disabled,
                    "ingress": ingress,
                    "is_sandboxes_enabled": is_sandboxes_enabled,
                    "load_balancer_type": load_balancer_type,
                    "public_load_balancer": public_load_balancer,
                    "tier": tier,
                    "trace_storage": trace_storage,
                    "vpc_cidr": vpc_cidr,
                    "azure_entra_tenant_id": azure_entra_tenant_id,
                    "resource_group_id": resource_group_id,
                    "custom_hostname": custom_hostname,
                    "private_link": private_link,
                    "sandboxes_enabled": sandboxes_enabled,
                    "gcp_project_id": gcp_project_id,
                    "provisioner_service_account": provisioner_service_account,
                    "byoiam_enabled": byoiam_enabled,
                    "certificate_secret_id": certificate_secret_id,
                    "image_registry": image_registry,
                    "mtu_bytes": mtu_bytes,
                },
                data_plane_create_params.DataPlaneCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DataPlane,
        )

    async def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DataPlane:
        """
        Returns a data plane and its saved provisioning settings in any lifecycle state.
        Requires BYOC and organization:infrastructure:read.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/orgs/current/data-planes/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DataPlane,
        )

    async def update(
        self,
        id: str,
        *,
        firewall: data_plane_update_params.Firewall | Omit = omit,
        fleet_oidc: data_plane_update_params.FleetOidc | Omit = omit,
        ingress: data_plane_update_params.Ingress | Omit = omit,
        maintenance_window: str | Omit = omit,
        sandbox_hosts: data_plane_update_params.SandboxHosts | Omit = omit,
        ttl: data_plane_update_params.Ttl | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DataPlane:
        """
        Update specific settings for a data plane owned by the caller's organization.

        Args:
          firewall: Firewall changes the outbound firewall. AWS only; fails when the firewall is
              disabled. Omitted fields keep their value.

          fleet_oidc: FleetOIDC changes the Fleet OIDC authentication settings. Not supported for GCP
              data planes. Omitted fields keep their value.

          ingress: Ingress is supported for AWS and GCP data planes. Ingress replaces the current
              allowed source CIDR list.

          maintenance_window: MaintenanceWindow is a weekly UTC window such as sun:02:00-sun:04:00, starting
              on the hour. It lasts 2 hours on AWS and GCP, or 4 hours on Azure.

          sandbox_hosts: SandboxHosts changes the sandbox host pool size. AWS only; fails when sandboxes
              are off. Omitted fields keep their value.

          ttl: TTL changes blob retention. Not supported for GCP data planes. Omitted fields
              keep their value.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._patch(
            path_template("/orgs/current/data-planes/{id}", id=id),
            body=await async_maybe_transform(
                {
                    "firewall": firewall,
                    "fleet_oidc": fleet_oidc,
                    "ingress": ingress,
                    "maintenance_window": maintenance_window,
                    "sandbox_hosts": sandbox_hosts,
                    "ttl": ttl,
                },
                data_plane_update_params.DataPlaneUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DataPlane,
        )

    async def list(
        self,
        *,
        view: Literal["FULL", "SUMMARY"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DataPlaneListResponse:
        """
        Returns up to 50 data planes owned by the caller's organization across all
        lifecycle states. Sorted by status priority (active first), then newest first.
        Requires BYOC to be enabled for the org. Omit view or use view=FULL for the full
        response (requires organization:infrastructure:read). view=SUMMARY returns only
        id, name, api_url, status, and workspaces and requires organization:read or
        organization:infrastructure:read. Without infrastructure read, workspace
        references are limited to the caller's memberships.

        Args:
          view: Response view. Specify once; omit for the full resource.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/orgs/current/data-planes",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"view": view}, data_plane_list_params.DataPlaneListParams),
            ),
            cast_to=DataPlaneListResponse,
        )

    async def delete(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DataPlane:
        """
        Verifies that the stored customer AWS role has delete permissions, that the
        stored Azure subscription is reachable, or that the stored GCP provisioner
        service account can be impersonated. Then removes linked workspaces and starts
        asynchronous deprovisioning for an active or provisioning_failed data plane
        owned by the caller's organization. Azure and GCP data planes can also be
        deleted while provisioning. Requires BYOC to be enabled for the org and
        organization:infrastructure:manage.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._delete(
            path_template("/orgs/current/data-planes/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DataPlane,
        )


class DataPlanesResourceWithRawResponse:
    def __init__(self, data_planes: DataPlanesResource) -> None:
        self._data_planes = data_planes

        self.create = to_raw_response_wrapper(
            data_planes.create,
        )
        self.retrieve = to_raw_response_wrapper(
            data_planes.retrieve,
        )
        self.update = to_raw_response_wrapper(
            data_planes.update,
        )
        self.list = to_raw_response_wrapper(
            data_planes.list,
        )
        self.delete = to_raw_response_wrapper(
            data_planes.delete,
        )


class AsyncDataPlanesResourceWithRawResponse:
    def __init__(self, data_planes: AsyncDataPlanesResource) -> None:
        self._data_planes = data_planes

        self.create = async_to_raw_response_wrapper(
            data_planes.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            data_planes.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            data_planes.update,
        )
        self.list = async_to_raw_response_wrapper(
            data_planes.list,
        )
        self.delete = async_to_raw_response_wrapper(
            data_planes.delete,
        )


class DataPlanesResourceWithStreamingResponse:
    def __init__(self, data_planes: DataPlanesResource) -> None:
        self._data_planes = data_planes

        self.create = to_streamed_response_wrapper(
            data_planes.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            data_planes.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            data_planes.update,
        )
        self.list = to_streamed_response_wrapper(
            data_planes.list,
        )
        self.delete = to_streamed_response_wrapper(
            data_planes.delete,
        )


class AsyncDataPlanesResourceWithStreamingResponse:
    def __init__(self, data_planes: AsyncDataPlanesResource) -> None:
        self._data_planes = data_planes

        self.create = async_to_streamed_response_wrapper(
            data_planes.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            data_planes.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            data_planes.update,
        )
        self.list = async_to_streamed_response_wrapper(
            data_planes.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            data_planes.delete,
        )
