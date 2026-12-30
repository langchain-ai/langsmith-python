# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from langsmith import Langsmith, AsyncLangsmith
from tests.utils import assert_matches_type
from langsmith.types.sandboxes import CommandCreateResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestCommands:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Langsmith) -> None:
        command = client.sandboxes.commands.create(
            sandbox_id="sandbox_id",
            command="string",
        )
        assert_matches_type(CommandCreateResponse, command, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Langsmith) -> None:
        command = client.sandboxes.commands.create(
            sandbox_id="sandbox_id",
            command="string",
            command_id="command_id",
            keep_alive=True,
            on_exit={
                "url": "url",
                "headers": {"foo": "string"},
                "metadata": {"foo": "bar"},
            },
            run_config={
                "env_vars": {"foo": "string"},
                "user": "user",
                "work_dir": "work_dir",
            },
            shell="shell",
            stdin="U3RhaW5sZXNzIHJvY2tz",
            timeout_seconds=0,
        )
        assert_matches_type(CommandCreateResponse, command, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Langsmith) -> None:

        response = client.sandboxes.commands.with_raw_response.create(
            sandbox_id="sandbox_id",
            command="string",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        command = response.parse()
        assert_matches_type(CommandCreateResponse, command, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Langsmith) -> None:
        with client.sandboxes.commands.with_streaming_response.create(
            sandbox_id="sandbox_id",
            command="string",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            command = response.parse()
            assert_matches_type(CommandCreateResponse, command, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create(self, client: Langsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            client.sandboxes.commands.with_raw_response.create(
                sandbox_id="",
                command="string",
            )


class TestAsyncCommands:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncLangsmith) -> None:
        command = await async_client.sandboxes.commands.create(
            sandbox_id="sandbox_id",
            command="string",
        )
        assert_matches_type(CommandCreateResponse, command, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncLangsmith) -> None:
        command = await async_client.sandboxes.commands.create(
            sandbox_id="sandbox_id",
            command="string",
            command_id="command_id",
            keep_alive=True,
            on_exit={
                "url": "url",
                "headers": {"foo": "string"},
                "metadata": {"foo": "bar"},
            },
            run_config={
                "env_vars": {"foo": "string"},
                "user": "user",
                "work_dir": "work_dir",
            },
            shell="shell",
            stdin="U3RhaW5sZXNzIHJvY2tz",
            timeout_seconds=0,
        )
        assert_matches_type(CommandCreateResponse, command, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.sandboxes.commands.with_raw_response.create(
            sandbox_id="sandbox_id",
            command="string",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        command = await response.parse()
        assert_matches_type(CommandCreateResponse, command, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncLangsmith) -> None:
        async with async_client.sandboxes.commands.with_streaming_response.create(
            sandbox_id="sandbox_id",
            command="string",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            command = await response.parse()
            assert_matches_type(CommandCreateResponse, command, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create(self, async_client: AsyncLangsmith) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            await async_client.sandboxes.commands.with_raw_response.create(
                sandbox_id="",
                command="string",
            )
