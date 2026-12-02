# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from langsmith import Langsmith, AsyncLangsmith
from tests.utils import assert_matches_type
from langsmith._utils import parse_datetime
from langsmith.types.sandboxes import NetworkActivity, NetworkLogQueryResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestNetworkLogs:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Langsmith) -> None:
        network_log = client.sandboxes.network_logs.retrieve(
            activity_id="activity_id",
            sandbox_id="sandbox_id",
        )
        assert_matches_type(NetworkActivity, network_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Langsmith) -> None:

        response = client.sandboxes.network_logs.with_raw_response.retrieve(
            activity_id="activity_id",
            sandbox_id="sandbox_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        network_log = response.parse()
        assert_matches_type(NetworkActivity, network_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Langsmith) -> None:
        with client.sandboxes.network_logs.with_streaming_response.retrieve(
            activity_id="activity_id",
            sandbox_id="sandbox_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            network_log = response.parse()
            assert_matches_type(NetworkActivity, network_log, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            client.sandboxes.network_logs.with_raw_response.retrieve(
                activity_id="activity_id",
                sandbox_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `activity_id` but received ''"):
            client.sandboxes.network_logs.with_raw_response.retrieve(
                activity_id="",
                sandbox_id="sandbox_id",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_query(self, client: Langsmith) -> None:
        network_log = client.sandboxes.network_logs.query(
            sandbox_id="sandbox_id",
        )
        assert_matches_type(NetworkLogQueryResponse, network_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_query_with_all_params(self, client: Langsmith) -> None:
        network_log = client.sandboxes.network_logs.query(
            sandbox_id="sandbox_id",
            auth_verdicts=["string"],
            cursor="cursor",
            destination="destination",
            destination_ports=[0],
            directions=["string"],
            from_=parse_datetime("2019-12-27T18:11:19.117Z"),
            http_statuses=[0],
            methods=["string"],
            outcomes=["string"],
            page_size=0,
            parent_activity_id="parent_activity_id",
            policy_verdicts=["string"],
            protocols=["string"],
            search="search",
            service_ports=[0],
            since="since",
            sources=["string"],
            to=parse_datetime("2019-12-27T18:11:19.117Z"),
            visibility=["string"],
        )
        assert_matches_type(NetworkLogQueryResponse, network_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_query(self, client: Langsmith) -> None:

        response = client.sandboxes.network_logs.with_raw_response.query(
            sandbox_id="sandbox_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        network_log = response.parse()
        assert_matches_type(NetworkLogQueryResponse, network_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_query(self, client: Langsmith) -> None:
        with client.sandboxes.network_logs.with_streaming_response.query(
            sandbox_id="sandbox_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            network_log = response.parse()
            assert_matches_type(NetworkLogQueryResponse, network_log, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_query(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            client.sandboxes.network_logs.with_raw_response.query(
                sandbox_id="",
            )


class TestAsyncNetworkLogs:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncLangsmith) -> None:
        network_log = await async_client.sandboxes.network_logs.retrieve(
            activity_id="activity_id",
            sandbox_id="sandbox_id",
        )
        assert_matches_type(NetworkActivity, network_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.sandboxes.network_logs.with_raw_response.retrieve(
            activity_id="activity_id",
            sandbox_id="sandbox_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        network_log = await response.parse()
        assert_matches_type(NetworkActivity, network_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncLangsmith) -> None:
        async with async_client.sandboxes.network_logs.with_streaming_response.retrieve(
            activity_id="activity_id",
            sandbox_id="sandbox_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            network_log = await response.parse()
            assert_matches_type(NetworkActivity, network_log, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            await async_client.sandboxes.network_logs.with_raw_response.retrieve(
                activity_id="activity_id",
                sandbox_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `activity_id` but received ''"):
            await async_client.sandboxes.network_logs.with_raw_response.retrieve(
                activity_id="",
                sandbox_id="sandbox_id",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_query(self, async_client: AsyncLangsmith) -> None:
        network_log = await async_client.sandboxes.network_logs.query(
            sandbox_id="sandbox_id",
        )
        assert_matches_type(NetworkLogQueryResponse, network_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_query_with_all_params(self, async_client: AsyncLangsmith) -> None:
        network_log = await async_client.sandboxes.network_logs.query(
            sandbox_id="sandbox_id",
            auth_verdicts=["string"],
            cursor="cursor",
            destination="destination",
            destination_ports=[0],
            directions=["string"],
            from_=parse_datetime("2019-12-27T18:11:19.117Z"),
            http_statuses=[0],
            methods=["string"],
            outcomes=["string"],
            page_size=0,
            parent_activity_id="parent_activity_id",
            policy_verdicts=["string"],
            protocols=["string"],
            search="search",
            service_ports=[0],
            since="since",
            sources=["string"],
            to=parse_datetime("2019-12-27T18:11:19.117Z"),
            visibility=["string"],
        )
        assert_matches_type(NetworkLogQueryResponse, network_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_query(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.sandboxes.network_logs.with_raw_response.query(
            sandbox_id="sandbox_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        network_log = await response.parse()
        assert_matches_type(NetworkLogQueryResponse, network_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_query(self, async_client: AsyncLangsmith) -> None:
        async with async_client.sandboxes.network_logs.with_streaming_response.query(
            sandbox_id="sandbox_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            network_log = await response.parse()
            assert_matches_type(NetworkLogQueryResponse, network_log, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_query(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            await async_client.sandboxes.network_logs.with_raw_response.query(
                sandbox_id="",
            )
