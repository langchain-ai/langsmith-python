# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from langsmith import Langsmith, AsyncLangsmith
from tests.utils import assert_matches_type
from langsmith.types import (
    Rule,
    Evaluator,
    EvaluatorListResponse,
)
from langsmith._utils import parse_datetime
from langsmith.pagination import SyncItemsCursorGetPagination, AsyncItemsCursorGetPagination

# pyright: reportDeprecated=false

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestEvaluators:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Langsmith) -> None:
        with pytest.warns(DeprecationWarning):
            evaluator = client.evaluators.list()

        assert_matches_type(EvaluatorListResponse, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Langsmith) -> None:
        with pytest.warns(DeprecationWarning):
            evaluator = client.evaluators.list(
                id=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e", "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                dataset_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                evaluator_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                include_backfill_progress=True,
                name_contains="name_contains",
                session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                tag_value_id=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e", "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                type="session",
            )

        assert_matches_type(EvaluatorListResponse, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Langsmith) -> None:

        with pytest.warns(DeprecationWarning):
            response = client.evaluators.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        evaluator = response.parse()
        assert_matches_type(EvaluatorListResponse, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Langsmith) -> None:
        with pytest.warns(DeprecationWarning):
            with client.evaluators.with_streaming_response.list() as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                evaluator = response.parse()
                assert_matches_type(EvaluatorListResponse, evaluator, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_decision_model(self, client: Langsmith) -> None:
        evaluator = client.evaluators.create_decision_model(
            display_name="display_name",
            prompt=[[{}, {}]],
            questions={
                "foo": {
                    "instructions": "instructions",
                    "type": "noul",
                }
            },
        )
        assert_matches_type(Evaluator, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_decision_model_with_all_params(self, client: Langsmith) -> None:
        evaluator = client.evaluators.create_decision_model(
            display_name="display_name",
            prompt=[[{}, {}]],
            questions={
                "foo": {
                    "instructions": "instructions",
                    "type": "noul",
                    "levels": ["string"],
                    "no": "no",
                    "options": ["string"],
                    "yes": "yes",
                }
            },
            base_url="base_url",
            dataset_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            filter="filter",
            group_by="thread_id",
            max_retries=0,
            model="model",
            model_headers={"foo": "string"},
            playground_settings_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            provider="typesafe",
            sampling_rate=0,
            session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            template_format="mustache",
            timeout_seconds=0,
            variable_mapping={"foo": "string"},
        )
        assert_matches_type(Evaluator, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_decision_model(self, client: Langsmith) -> None:

        response = client.evaluators.with_raw_response.create_decision_model(
            display_name="display_name",
            prompt=[[{}, {}]],
            questions={
                "foo": {
                    "instructions": "instructions",
                    "type": "noul",
                }
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        evaluator = response.parse()
        assert_matches_type(Evaluator, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_decision_model(self, client: Langsmith) -> None:
        with client.evaluators.with_streaming_response.create_decision_model(
            display_name="display_name",
            prompt=[[{}, {}]],
            questions={
                "foo": {
                    "instructions": "instructions",
                    "type": "noul",
                }
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            evaluator = response.parse()
            assert_matches_type(Evaluator, evaluator, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_rule(self, client: Langsmith) -> None:
        evaluator = client.evaluators.create_rule(
            display_name="display_name",
            sampling_rate=0,
        )
        assert_matches_type(Evaluator, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_rule_with_all_params(self, client: Langsmith) -> None:
        evaluator = client.evaluators.create_rule(
            display_name="display_name",
            sampling_rate=0,
            add_to_annotation_queue_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            add_to_dataset_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            add_to_dataset_prefer_correction=True,
            alerts=[
                {
                    "routing_key": "routing_key",
                    "severity": "critical",
                    "summary": "summary",
                    "type": "pagerduty",
                }
            ],
            backfill_from=parse_datetime("2019-12-27T18:11:19.117Z"),
            code_evaluators=[
                {
                    "code": "code",
                    "advanced_features_enabled": True,
                    "code_evaluator_input": "thread",
                    "language": "python",
                    "require_attachments": True,
                }
            ],
            create_alignment_queue=True,
            dataset_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            evaluator_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            evaluator_version=0,
            evaluators=[
                {
                    "structured": {
                        "hub_ref": "hub_ref",
                        "model": {"foo": "bar"},
                        "playground_settings_id": "playground_settings_id",
                        "prompt": [[{}, {}]],
                        "schema": {"foo": "bar"},
                        "template_format": "template_format",
                        "variable_mapping": {"foo": "string"},
                    }
                }
            ],
            extend_annotation_queue_trace_retention=True,
            extend_dataset_trace_retention=True,
            extend_evaluator_trace_retention=True,
            extend_only=True,
            extend_webhook_trace_retention=True,
            filter="filter",
            group_by="thread_id",
            include_extended_stats=True,
            is_enabled=True,
            is_tracing_disabled=True,
            num_few_shot_examples=0,
            session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            spend_limit={
                "limit_usd": 1,
                "window": "weekly",
            },
            thread_filter="thread_filter",
            trace_filter="trace_filter",
            tracer_session_issue_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            transient=True,
            tree_filter="tree_filter",
            use_corrections_dataset=True,
            webhooks=[
                {
                    "url": "url",
                    "headers": {"foo": "string"},
                }
            ],
        )
        assert_matches_type(Evaluator, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_rule(self, client: Langsmith) -> None:

        response = client.evaluators.with_raw_response.create_rule(
            display_name="display_name",
            sampling_rate=0,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        evaluator = response.parse()
        assert_matches_type(Evaluator, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_rule(self, client: Langsmith) -> None:
        with client.evaluators.with_streaming_response.create_rule(
            display_name="display_name",
            sampling_rate=0,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            evaluator = response.parse()
            assert_matches_type(Evaluator, evaluator, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_trajectory_model(self, client: Langsmith) -> None:
        evaluator = client.evaluators.create_trajectory_model(
            display_name="display_name",
            questions={
                "foo": {
                    "instructions": "instructions",
                    "type": "noul",
                }
            },
            session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(Evaluator, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_trajectory_model_with_all_params(self, client: Langsmith) -> None:
        evaluator = client.evaluators.create_trajectory_model(
            display_name="display_name",
            questions={
                "foo": {
                    "instructions": "instructions",
                    "type": "noul",
                    "levels": ["string"],
                    "no": "no",
                    "options": ["string"],
                    "yes": "yes",
                }
            },
            session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            filter="filter",
            sampling_rate=0,
        )
        assert_matches_type(Evaluator, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_trajectory_model(self, client: Langsmith) -> None:

        response = client.evaluators.with_raw_response.create_trajectory_model(
            display_name="display_name",
            questions={
                "foo": {
                    "instructions": "instructions",
                    "type": "noul",
                }
            },
            session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        evaluator = response.parse()
        assert_matches_type(Evaluator, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_trajectory_model(self, client: Langsmith) -> None:
        with client.evaluators.with_streaming_response.create_trajectory_model(
            display_name="display_name",
            questions={
                "foo": {
                    "instructions": "instructions",
                    "type": "noul",
                }
            },
            session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            evaluator = response.parse()
            assert_matches_type(Evaluator, evaluator, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_v2(self, client: Langsmith) -> None:
        evaluator = client.evaluators.list_v2()
        assert_matches_type(SyncItemsCursorGetPagination[Rule], evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_v2_with_all_params(self, client: Langsmith) -> None:
        evaluator = client.evaluators.list_v2(
            id=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            cursor="cursor",
            dataset_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            evaluator_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            include_backfill_progress=True,
            name_contains="name_contains",
            page_size=1,
            project_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            tag_value_id=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            type="PROJECT",
        )
        assert_matches_type(SyncItemsCursorGetPagination[Rule], evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_v2(self, client: Langsmith) -> None:

        response = client.evaluators.with_raw_response.list_v2()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        evaluator = response.parse()
        assert_matches_type(SyncItemsCursorGetPagination[Rule], evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_v2(self, client: Langsmith) -> None:
        with client.evaluators.with_streaming_response.list_v2() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            evaluator = response.parse()
            assert_matches_type(SyncItemsCursorGetPagination[Rule], evaluator, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncEvaluators:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncLangsmith) -> None:
        with pytest.warns(DeprecationWarning):
            evaluator = await async_client.evaluators.list()

        assert_matches_type(EvaluatorListResponse, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncLangsmith) -> None:
        with pytest.warns(DeprecationWarning):
            evaluator = await async_client.evaluators.list(
                id=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e", "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                dataset_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                evaluator_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                include_backfill_progress=True,
                name_contains="name_contains",
                session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                tag_value_id=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e", "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                type="session",
            )

        assert_matches_type(EvaluatorListResponse, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncLangsmith) -> None:

        with pytest.warns(DeprecationWarning):
            response = await async_client.evaluators.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        evaluator = await response.parse()
        assert_matches_type(EvaluatorListResponse, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncLangsmith) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.evaluators.with_streaming_response.list() as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                evaluator = await response.parse()
                assert_matches_type(EvaluatorListResponse, evaluator, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_decision_model(self, async_client: AsyncLangsmith) -> None:
        evaluator = await async_client.evaluators.create_decision_model(
            display_name="display_name",
            prompt=[[{}, {}]],
            questions={
                "foo": {
                    "instructions": "instructions",
                    "type": "noul",
                }
            },
        )
        assert_matches_type(Evaluator, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_decision_model_with_all_params(self, async_client: AsyncLangsmith) -> None:
        evaluator = await async_client.evaluators.create_decision_model(
            display_name="display_name",
            prompt=[[{}, {}]],
            questions={
                "foo": {
                    "instructions": "instructions",
                    "type": "noul",
                    "levels": ["string"],
                    "no": "no",
                    "options": ["string"],
                    "yes": "yes",
                }
            },
            base_url="base_url",
            dataset_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            filter="filter",
            group_by="thread_id",
            max_retries=0,
            model="model",
            model_headers={"foo": "string"},
            playground_settings_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            provider="typesafe",
            sampling_rate=0,
            session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            template_format="mustache",
            timeout_seconds=0,
            variable_mapping={"foo": "string"},
        )
        assert_matches_type(Evaluator, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_decision_model(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.evaluators.with_raw_response.create_decision_model(
            display_name="display_name",
            prompt=[[{}, {}]],
            questions={
                "foo": {
                    "instructions": "instructions",
                    "type": "noul",
                }
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        evaluator = await response.parse()
        assert_matches_type(Evaluator, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_decision_model(self, async_client: AsyncLangsmith) -> None:
        async with async_client.evaluators.with_streaming_response.create_decision_model(
            display_name="display_name",
            prompt=[[{}, {}]],
            questions={
                "foo": {
                    "instructions": "instructions",
                    "type": "noul",
                }
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            evaluator = await response.parse()
            assert_matches_type(Evaluator, evaluator, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_rule(self, async_client: AsyncLangsmith) -> None:
        evaluator = await async_client.evaluators.create_rule(
            display_name="display_name",
            sampling_rate=0,
        )
        assert_matches_type(Evaluator, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_rule_with_all_params(self, async_client: AsyncLangsmith) -> None:
        evaluator = await async_client.evaluators.create_rule(
            display_name="display_name",
            sampling_rate=0,
            add_to_annotation_queue_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            add_to_dataset_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            add_to_dataset_prefer_correction=True,
            alerts=[
                {
                    "routing_key": "routing_key",
                    "severity": "critical",
                    "summary": "summary",
                    "type": "pagerduty",
                }
            ],
            backfill_from=parse_datetime("2019-12-27T18:11:19.117Z"),
            code_evaluators=[
                {
                    "code": "code",
                    "advanced_features_enabled": True,
                    "code_evaluator_input": "thread",
                    "language": "python",
                    "require_attachments": True,
                }
            ],
            create_alignment_queue=True,
            dataset_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            evaluator_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            evaluator_version=0,
            evaluators=[
                {
                    "structured": {
                        "hub_ref": "hub_ref",
                        "model": {"foo": "bar"},
                        "playground_settings_id": "playground_settings_id",
                        "prompt": [[{}, {}]],
                        "schema": {"foo": "bar"},
                        "template_format": "template_format",
                        "variable_mapping": {"foo": "string"},
                    }
                }
            ],
            extend_annotation_queue_trace_retention=True,
            extend_dataset_trace_retention=True,
            extend_evaluator_trace_retention=True,
            extend_only=True,
            extend_webhook_trace_retention=True,
            filter="filter",
            group_by="thread_id",
            include_extended_stats=True,
            is_enabled=True,
            is_tracing_disabled=True,
            num_few_shot_examples=0,
            session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            spend_limit={
                "limit_usd": 1,
                "window": "weekly",
            },
            thread_filter="thread_filter",
            trace_filter="trace_filter",
            tracer_session_issue_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            transient=True,
            tree_filter="tree_filter",
            use_corrections_dataset=True,
            webhooks=[
                {
                    "url": "url",
                    "headers": {"foo": "string"},
                }
            ],
        )
        assert_matches_type(Evaluator, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_rule(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.evaluators.with_raw_response.create_rule(
            display_name="display_name",
            sampling_rate=0,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        evaluator = await response.parse()
        assert_matches_type(Evaluator, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_rule(self, async_client: AsyncLangsmith) -> None:
        async with async_client.evaluators.with_streaming_response.create_rule(
            display_name="display_name",
            sampling_rate=0,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            evaluator = await response.parse()
            assert_matches_type(Evaluator, evaluator, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_trajectory_model(self, async_client: AsyncLangsmith) -> None:
        evaluator = await async_client.evaluators.create_trajectory_model(
            display_name="display_name",
            questions={
                "foo": {
                    "instructions": "instructions",
                    "type": "noul",
                }
            },
            session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(Evaluator, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_trajectory_model_with_all_params(self, async_client: AsyncLangsmith) -> None:
        evaluator = await async_client.evaluators.create_trajectory_model(
            display_name="display_name",
            questions={
                "foo": {
                    "instructions": "instructions",
                    "type": "noul",
                    "levels": ["string"],
                    "no": "no",
                    "options": ["string"],
                    "yes": "yes",
                }
            },
            session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            filter="filter",
            sampling_rate=0,
        )
        assert_matches_type(Evaluator, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_trajectory_model(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.evaluators.with_raw_response.create_trajectory_model(
            display_name="display_name",
            questions={
                "foo": {
                    "instructions": "instructions",
                    "type": "noul",
                }
            },
            session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        evaluator = await response.parse()
        assert_matches_type(Evaluator, evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_trajectory_model(self, async_client: AsyncLangsmith) -> None:
        async with async_client.evaluators.with_streaming_response.create_trajectory_model(
            display_name="display_name",
            questions={
                "foo": {
                    "instructions": "instructions",
                    "type": "noul",
                }
            },
            session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            evaluator = await response.parse()
            assert_matches_type(Evaluator, evaluator, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_v2(self, async_client: AsyncLangsmith) -> None:
        evaluator = await async_client.evaluators.list_v2()
        assert_matches_type(AsyncItemsCursorGetPagination[Rule], evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_v2_with_all_params(self, async_client: AsyncLangsmith) -> None:
        evaluator = await async_client.evaluators.list_v2(
            id=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            cursor="cursor",
            dataset_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            evaluator_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            include_backfill_progress=True,
            name_contains="name_contains",
            page_size=1,
            project_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            tag_value_id=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            type="PROJECT",
        )
        assert_matches_type(AsyncItemsCursorGetPagination[Rule], evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_v2(self, async_client: AsyncLangsmith) -> None:

        response = await async_client.evaluators.with_raw_response.list_v2()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        evaluator = await response.parse()
        assert_matches_type(AsyncItemsCursorGetPagination[Rule], evaluator, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_v2(self, async_client: AsyncLangsmith) -> None:
        async with async_client.evaluators.with_streaming_response.list_v2() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            evaluator = await response.parse()
            assert_matches_type(AsyncItemsCursorGetPagination[Rule], evaluator, path=["response"])

        assert cast(Any, response.is_closed) is True
