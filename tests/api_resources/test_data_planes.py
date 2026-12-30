# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from langsmith import Langsmith, AsyncLangsmith
from tests.utils import assert_matches_type
from langsmith.types import (
    DataPlane,
    DataPlaneListResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestDataPlanes:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_1(self, client: Langsmith) -> None:
        data_plane = client.data_planes.create(
            name="name",
            region="region",
            role_arn="role_arn",
        )
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_1(self, client: Langsmith) -> None:
        data_plane = client.data_planes.create(
            name="name",
            region="region",
            role_arn="role_arn",
            additional_tags=[
                {
                    "key": "x",
                    "value": "value",
                }
            ],
            byoiam={
                "is_enabled": True,
                "resource_names": {
                    "karpenter_instance_profile_name": "karpenter_instance_profile_name",
                    "role_names": {"foo": "string"},
                },
            },
            byovpc={
                "private_app_subnet_ids": ["string"],
                "private_db_subnet_ids": ["string"],
                "public_subnet_ids": ["string"],
                "vpc_id": "vpc_id",
            },
            custom_domain={
                "certificate_arn": "certificate_arn",
                "hostname": "hostname",
            },
            customer_managed_keys={
                "key_arn": "key_arn",
                "service_key_arns": {"foo": "string"},
            },
            eks_api_privatelink_disabled=True,
            ingress={"allowed_source_cidrs": ["string"]},
            is_sandboxes_enabled=True,
            load_balancer_type="NLB",
            public_load_balancer=True,
            tier="PROD",
            trace_storage="CLICKHOUSE",
            vpc_cidr="vpc_cidr",
        )
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_1(self, client: Langsmith) -> None:

        response = client.data_planes.with_raw_response.create(
            name="name",
            region="region",
            role_arn="role_arn",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        data_plane = response.parse()
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_1(self, client: Langsmith) -> None:
        with client.data_planes.with_streaming_response.create(
            name="name",
            region="region",
            role_arn="role_arn",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            data_plane = response.parse()
            assert_matches_type(DataPlane, data_plane, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_2(self, client: Langsmith) -> None:
        data_plane = client.data_planes.create(
            azure_entra_tenant_id="azure_entra_tenant_id",
            name="name",
            region="region",
            resource_group_id="resource_group_id",
            vpc_cidr="vpc_cidr",
        )
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_2(self, client: Langsmith) -> None:
        data_plane = client.data_planes.create(
            azure_entra_tenant_id="azure_entra_tenant_id",
            name="name",
            region="region",
            resource_group_id="resource_group_id",
            vpc_cidr="vpc_cidr",
            additional_tags=[
                {
                    "key": "x",
                    "value": "value",
                }
            ],
            byoiam={"is_enabled": True},
            custom_hostname="custom_hostname",
            private_link=True,
            public_load_balancer=True,
            sandboxes_enabled=True,
            tier="PROD",
        )
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_2(self, client: Langsmith) -> None:

        response = client.data_planes.with_raw_response.create(
            azure_entra_tenant_id="azure_entra_tenant_id",
            name="name",
            region="region",
            resource_group_id="resource_group_id",
            vpc_cidr="vpc_cidr",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        data_plane = response.parse()
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_2(self, client: Langsmith) -> None:
        with client.data_planes.with_streaming_response.create(
            azure_entra_tenant_id="azure_entra_tenant_id",
            name="name",
            region="region",
            resource_group_id="resource_group_id",
            vpc_cidr="vpc_cidr",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            data_plane = response.parse()
            assert_matches_type(DataPlane, data_plane, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_3(self, client: Langsmith) -> None:
        data_plane = client.data_planes.create(
            gcp_project_id="gcp_project_id",
            name="name",
            provisioner_service_account="provisioner_service_account",
            region="region",
            vpc_cidr="vpc_cidr",
        )
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_3(self, client: Langsmith) -> None:
        data_plane = client.data_planes.create(
            gcp_project_id="gcp_project_id",
            name="name",
            provisioner_service_account="provisioner_service_account",
            region="region",
            vpc_cidr="vpc_cidr",
            byoiam_enabled=True,
            certificate_secret_id="certificate_secret_id",
            custom_hostname="custom_hostname",
            image_registry={
                "location": "location",
                "repository_id": "repository_id",
            },
            mtu_bytes=0,
            public_load_balancer=True,
            sandboxes_enabled=True,
        )
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_3(self, client: Langsmith) -> None:

        response = client.data_planes.with_raw_response.create(
            gcp_project_id="gcp_project_id",
            name="name",
            provisioner_service_account="provisioner_service_account",
            region="region",
            vpc_cidr="vpc_cidr",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        data_plane = response.parse()
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_3(self, client: Langsmith) -> None:
        with client.data_planes.with_streaming_response.create(
            gcp_project_id="gcp_project_id",
            name="name",
            provisioner_service_account="provisioner_service_account",
            region="region",
            vpc_cidr="vpc_cidr",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            data_plane = response.parse()
            assert_matches_type(DataPlane, data_plane, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Langsmith) -> None:
        data_plane = client.data_planes.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Langsmith) -> None:

        response = client.data_planes.with_raw_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        data_plane = response.parse()
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Langsmith) -> None:
        with client.data_planes.with_streaming_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            data_plane = response.parse()
            assert_matches_type(DataPlane, data_plane, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.data_planes.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Langsmith) -> None:
        data_plane = client.data_planes.update(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Langsmith) -> None:
        data_plane = client.data_planes.update(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            firewall={
                "allow_http": True,
                "allowed_cidrs": {"foo": [0]},
                "allowed_domains": ["string"],
            },
            fleet_oidc={
                "audience": "audience",
                "email_claim": "email_claim",
                "groups_claim": "groups_claim",
                "is_enabled": True,
                "issuer_url": "issuer_url",
                "provider": "provider",
                "subject_claim": "subject_claim",
                "tenant_claim": "tenant_claim",
                "tenant_mappings": {"foo": "string"},
            },
            ingress={"allowed_source_cidrs": ["string"]},
            maintenance_window="maintenance_window",
            sandbox_hosts={
                "headroom_hosts": 0,
                "max_hosts": 1,
                "min_hosts": 1,
            },
            ttl={
                "enabled": True,
                "long_days": 0,
                "short_days": 0,
            },
        )
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Langsmith) -> None:

        response = client.data_planes.with_raw_response.update(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        data_plane = response.parse()
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Langsmith) -> None:
        with client.data_planes.with_streaming_response.update(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            data_plane = response.parse()
            assert_matches_type(DataPlane, data_plane, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.data_planes.with_raw_response.update(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Langsmith) -> None:
        data_plane = client.data_planes.list()
        assert_matches_type(DataPlaneListResponse, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Langsmith) -> None:
        data_plane = client.data_planes.list(
            view="FULL",
        )
        assert_matches_type(DataPlaneListResponse, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Langsmith) -> None:

        response = client.data_planes.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        data_plane = response.parse()
        assert_matches_type(DataPlaneListResponse, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Langsmith) -> None:
        with client.data_planes.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            data_plane = response.parse()
            assert_matches_type(DataPlaneListResponse, data_plane, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Langsmith) -> None:
        data_plane = client.data_planes.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Langsmith) -> None:

        response = client.data_planes.with_raw_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        data_plane = response.parse()
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Langsmith) -> None:
        with client.data_planes.with_streaming_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            data_plane = response.parse()
            assert_matches_type(DataPlane, data_plane, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.data_planes.with_raw_response.delete(
                "",
            )


class TestAsyncDataPlanes:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_1(self, async_client: AsyncLangsmith) -> None:
        data_plane = await async_client.data_planes.create(
            name="name",
            region="region",
            role_arn="role_arn",
        )
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_1(self, async_client: AsyncLangsmith) -> None:
        data_plane = await async_client.data_planes.create(
            name="name",
            region="region",
            role_arn="role_arn",
            additional_tags=[
                {
                    "key": "x",
                    "value": "value",
                }
            ],
            byoiam={
                "is_enabled": True,
                "resource_names": {
                    "karpenter_instance_profile_name": "karpenter_instance_profile_name",
                    "role_names": {"foo": "string"},
                },
            },
            byovpc={
                "private_app_subnet_ids": ["string"],
                "private_db_subnet_ids": ["string"],
                "public_subnet_ids": ["string"],
                "vpc_id": "vpc_id",
            },
            custom_domain={
                "certificate_arn": "certificate_arn",
                "hostname": "hostname",
            },
            customer_managed_keys={
                "key_arn": "key_arn",
                "service_key_arns": {"foo": "string"},
            },
            eks_api_privatelink_disabled=True,
            ingress={"allowed_source_cidrs": ["string"]},
            is_sandboxes_enabled=True,
            load_balancer_type="NLB",
            public_load_balancer=True,
            tier="PROD",
            trace_storage="CLICKHOUSE",
            vpc_cidr="vpc_cidr",
        )
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_1(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.data_planes.with_raw_response.create(
            name="name",
            region="region",
            role_arn="role_arn",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        data_plane = await response.parse()
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_1(self, async_client: AsyncLangsmith) -> None:
        async with async_client.data_planes.with_streaming_response.create(
            name="name",
            region="region",
            role_arn="role_arn",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            data_plane = await response.parse()
            assert_matches_type(DataPlane, data_plane, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_2(self, async_client: AsyncLangsmith) -> None:
        data_plane = await async_client.data_planes.create(
            azure_entra_tenant_id="azure_entra_tenant_id",
            name="name",
            region="region",
            resource_group_id="resource_group_id",
            vpc_cidr="vpc_cidr",
        )
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_2(self, async_client: AsyncLangsmith) -> None:
        data_plane = await async_client.data_planes.create(
            azure_entra_tenant_id="azure_entra_tenant_id",
            name="name",
            region="region",
            resource_group_id="resource_group_id",
            vpc_cidr="vpc_cidr",
            additional_tags=[
                {
                    "key": "x",
                    "value": "value",
                }
            ],
            byoiam={"is_enabled": True},
            custom_hostname="custom_hostname",
            private_link=True,
            public_load_balancer=True,
            sandboxes_enabled=True,
            tier="PROD",
        )
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_2(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.data_planes.with_raw_response.create(
            azure_entra_tenant_id="azure_entra_tenant_id",
            name="name",
            region="region",
            resource_group_id="resource_group_id",
            vpc_cidr="vpc_cidr",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        data_plane = await response.parse()
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_2(self, async_client: AsyncLangsmith) -> None:
        async with async_client.data_planes.with_streaming_response.create(
            azure_entra_tenant_id="azure_entra_tenant_id",
            name="name",
            region="region",
            resource_group_id="resource_group_id",
            vpc_cidr="vpc_cidr",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            data_plane = await response.parse()
            assert_matches_type(DataPlane, data_plane, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_3(self, async_client: AsyncLangsmith) -> None:
        data_plane = await async_client.data_planes.create(
            gcp_project_id="gcp_project_id",
            name="name",
            provisioner_service_account="provisioner_service_account",
            region="region",
            vpc_cidr="vpc_cidr",
        )
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_3(self, async_client: AsyncLangsmith) -> None:
        data_plane = await async_client.data_planes.create(
            gcp_project_id="gcp_project_id",
            name="name",
            provisioner_service_account="provisioner_service_account",
            region="region",
            vpc_cidr="vpc_cidr",
            byoiam_enabled=True,
            certificate_secret_id="certificate_secret_id",
            custom_hostname="custom_hostname",
            image_registry={
                "location": "location",
                "repository_id": "repository_id",
            },
            mtu_bytes=0,
            public_load_balancer=True,
            sandboxes_enabled=True,
        )
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_3(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.data_planes.with_raw_response.create(
            gcp_project_id="gcp_project_id",
            name="name",
            provisioner_service_account="provisioner_service_account",
            region="region",
            vpc_cidr="vpc_cidr",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        data_plane = await response.parse()
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_3(self, async_client: AsyncLangsmith) -> None:
        async with async_client.data_planes.with_streaming_response.create(
            gcp_project_id="gcp_project_id",
            name="name",
            provisioner_service_account="provisioner_service_account",
            region="region",
            vpc_cidr="vpc_cidr",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            data_plane = await response.parse()
            assert_matches_type(DataPlane, data_plane, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncLangsmith) -> None:
        data_plane = await async_client.data_planes.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.data_planes.with_raw_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        data_plane = await response.parse()
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncLangsmith) -> None:
        async with async_client.data_planes.with_streaming_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            data_plane = await response.parse()
            assert_matches_type(DataPlane, data_plane, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.data_planes.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncLangsmith) -> None:
        data_plane = await async_client.data_planes.update(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncLangsmith) -> None:
        data_plane = await async_client.data_planes.update(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            firewall={
                "allow_http": True,
                "allowed_cidrs": {"foo": [0]},
                "allowed_domains": ["string"],
            },
            fleet_oidc={
                "audience": "audience",
                "email_claim": "email_claim",
                "groups_claim": "groups_claim",
                "is_enabled": True,
                "issuer_url": "issuer_url",
                "provider": "provider",
                "subject_claim": "subject_claim",
                "tenant_claim": "tenant_claim",
                "tenant_mappings": {"foo": "string"},
            },
            ingress={"allowed_source_cidrs": ["string"]},
            maintenance_window="maintenance_window",
            sandbox_hosts={
                "headroom_hosts": 0,
                "max_hosts": 1,
                "min_hosts": 1,
            },
            ttl={
                "enabled": True,
                "long_days": 0,
                "short_days": 0,
            },
        )
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.data_planes.with_raw_response.update(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        data_plane = await response.parse()
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncLangsmith) -> None:
        async with async_client.data_planes.with_streaming_response.update(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            data_plane = await response.parse()
            assert_matches_type(DataPlane, data_plane, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.data_planes.with_raw_response.update(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncLangsmith) -> None:
        data_plane = await async_client.data_planes.list()
        assert_matches_type(DataPlaneListResponse, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncLangsmith) -> None:
        data_plane = await async_client.data_planes.list(
            view="FULL",
        )
        assert_matches_type(DataPlaneListResponse, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.data_planes.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        data_plane = await response.parse()
        assert_matches_type(DataPlaneListResponse, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncLangsmith) -> None:
        async with async_client.data_planes.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            data_plane = await response.parse()
            assert_matches_type(DataPlaneListResponse, data_plane, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncLangsmith) -> None:
        data_plane = await async_client.data_planes.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.data_planes.with_raw_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        data_plane = await response.parse()
        assert_matches_type(DataPlane, data_plane, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncLangsmith) -> None:
        async with async_client.data_planes.with_streaming_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            data_plane = await response.parse()
            assert_matches_type(DataPlane, data_plane, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.data_planes.with_raw_response.delete(
                "",
            )
