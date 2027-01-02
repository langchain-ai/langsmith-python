"""Tests for AsyncExperimentResults edge cases."""

import asyncio
import uuid
from datetime import datetime, timezone
from unittest.mock import AsyncMock, MagicMock

import pytest

from langsmith import schemas as ls_schemas
from langsmith.evaluation._arunner import AsyncExperimentResults
from langsmith.evaluation._runner import ExperimentResultRow


def _make_result(i: int) -> ExperimentResultRow:
    """Create a minimal ExperimentResultRow for testing."""
    example_id = uuid.uuid4()
    run_id = uuid.uuid4()
    return ExperimentResultRow(
        run=ls_schemas.Run(
            id=run_id,
            name=f"run-{i}",
            run_type="chain",
            inputs={"in": i},
            outputs={"out": i},
            start_time=datetime.now(tz=timezone.utc),
            trace_id=run_id,
            dotted_order=f"20210901T000000000000{run_id}",
        ),
        example=ls_schemas.Example(
            id=example_id,
            dataset_id=uuid.uuid4(),
            inputs={"in": i},
            created_at=datetime.now(tz=timezone.utc),
        ),
        evaluation_results={"results": []},
    )


def _make_manager(
    results: list[ExperimentResultRow],
    summary: dict | None = None,
    error_after: int | None = None,
    summary_error: BaseException | None = None,
):
    """Build a mock _AsyncExperimentManager.

    Args:
        results: Results to yield from aget_results().
        summary: Summary scores to return. Defaults to empty.
        error_after: If set, raise RuntimeError after yielding this many results.
        summary_error: If set, raise this from aget_summary_scores().
    """
    manager = MagicMock()
    manager.experiment_name = "test-experiment"

    async def _aget_results():
        for i, r in enumerate(results):
            if error_after is not None and i >= error_after:
                raise RuntimeError(f"producer failed at index {i}")
            yield r

    manager.aget_results = _aget_results

    if summary_error is not None:
        manager.aget_summary_scores = AsyncMock(side_effect=summary_error)
    else:
        manager.aget_summary_scores = AsyncMock(return_value=summary or {"results": []})

    return manager


async def test_iterates_all_results():
    """All results from the producer are yielded to the consumer."""
    items = [_make_result(i) for i in range(5)]
    manager = _make_manager(items)

    results = AsyncExperimentResults(manager)
    collected = [r async for r in results]

    assert len(collected) == 5
    for i, r in enumerate(collected):
        assert r["run"].name == f"run-{i}"


async def test_empty_results():
    """Iterating with zero results immediately stops."""
    manager = _make_manager([])
    results = AsyncExperimentResults(manager)

    collected = [r async for r in results]
    assert collected == []


async def test_exception_propagates_from_producer():
    """If aget_results() raises, __anext__ surfaces the real exception."""
    items = [_make_result(i) for i in range(5)]
    manager = _make_manager(items, error_after=3)

    results = AsyncExperimentResults(manager)
    collected = []
    with pytest.raises(RuntimeError, match="producer failed at index 3"):
        async for r in results:
            collected.append(r)

    # The 3 results yielded before the error should have been delivered.
    assert len(collected) == 3


async def test_summary_error_propagates():
    """If aget_summary_scores() raises, __anext__ surfaces the exception."""
    items = [_make_result(i) for i in range(2)]
    manager = _make_manager(items, summary_error=RuntimeError("summary failed"))

    results = AsyncExperimentResults(manager)
    collected = []
    with pytest.raises(RuntimeError, match="summary failed"):
        async for r in results:
            collected.append(r)

    # All items were yielded before the summary error.
    assert len(collected) == 2


async def _drain(results: AsyncExperimentResults, collected: list) -> None:
    """Drain results into collected, failing fast instead of hanging forever."""

    async def _consume() -> None:
        async for r in results:
            collected.append(r)

    await asyncio.wait_for(_consume(), timeout=5)


async def test_exception_propagates_when_producer_awaits_before_failing():
    """A producer that awaits (e.g. network I/O) before raising must not hang.

    The consumer is parked in Condition.wait() when the producer task dies, so
    the task must notify waiters on failure for __anext__ to see it is done.
    """
    item = _make_result(0)
    manager = _make_manager([])

    async def _aget_results():
        yield item
        await asyncio.sleep(0.05)
        raise RuntimeError("transient API error")

    manager.aget_results = _aget_results

    results = AsyncExperimentResults(manager)
    collected: list = []
    with pytest.raises(RuntimeError, match="transient API error"):
        await _drain(results, collected)
    assert collected == [item]


async def test_summary_error_propagates_when_summary_awaits_before_failing():
    """An aget_summary_scores() that awaits before raising must not hang."""
    items = [_make_result(i) for i in range(2)]
    manager = _make_manager(items)

    async def _failing_summary():
        await asyncio.sleep(0.05)
        raise RuntimeError("summary failed")

    manager.aget_summary_scores = _failing_summary

    results = AsyncExperimentResults(manager)
    collected: list = []
    with pytest.raises(RuntimeError, match="summary failed"):
        await _drain(results, collected)
    assert len(collected) == 2


async def test_wait_raises_on_producer_error():
    """.wait() re-raises the producer exception."""
    items = [_make_result(i) for i in range(3)]
    manager = _make_manager(items, error_after=1)

    results = AsyncExperimentResults(manager)
    with pytest.raises(RuntimeError, match="producer failed at index 1"):
        await results.wait()


async def test_wait_completes_on_success():
    """.wait() returns cleanly when the producer succeeds."""
    items = [_make_result(i) for i in range(3)]
    manager = _make_manager(items)

    results = AsyncExperimentResults(manager)
    await results.wait()
    assert len(results) == 3


async def test_len_reflects_buffered_results():
    """len() reflects how many results the producer has buffered so far."""
    items = [_make_result(i) for i in range(4)]
    manager = _make_manager(items)

    results = AsyncExperimentResults(manager)
    # Wait for the producer to finish.
    await results.wait()
    assert len(results) == 4


async def test_awith_predictions_and_evaluators_waits_and_shuts_down_executor():
    """Feedback executor waits for submitted feedback and shuts down on completion."""
    import threading
    import time

    from types import SimpleNamespace

    from langsmith.evaluation._arunner import _AsyncExperimentManager
    from langsmith.evaluation.evaluator import EvaluationResult

    example_id = uuid.uuid4()
    example = ls_schemas.Example(
        id=example_id,
        dataset_id=uuid.uuid4(),
        inputs={"x": 1},
        outputs={"y": 2},
        created_at=datetime.now(tz=timezone.utc),
    )

    feedback_done = threading.Event()
    recorded_executors = []

    fake_client = MagicMock()
    fake_client.create_feedback = MagicMock(side_effect=lambda **kwargs: (time.sleep(0.1), feedback_done.set()))
    fake_client._select_eval_results = lambda resp: (
        [EvaluationResult(**r) if isinstance(r, dict) else r for r in resp["results"]]
        if isinstance(resp, dict)
        else [EvaluationResult(**resp) if isinstance(resp, dict) else resp]
    )
    fake_client.list_dataset_versions = MagicMock(return_value=[])
    fake_client.list_dataset_splits = MagicMock(return_value=[])
    fake_client.update_project = MagicMock()

    def _log_eval_feedback(eval_resp, run, source_info=None, project_id=None, *, _executor=None):
        recorded_executors.append(_executor)
        assert _executor is not None
        _executor.submit(fake_client.create_feedback, run_id=run.id, key="score", score=1.0)
        return []

    fake_client._log_evaluation_feedback = _log_eval_feedback

    experiment = SimpleNamespace(
        id=uuid.uuid4(),
        name="exp-test",
        metadata={},
    )
    manager = _AsyncExperimentManager(
        [example],
        client=fake_client,
        experiment=experiment,
        upload_runs=True,
        disable_evaluator_tracing=True,
    )

    async def target(inputs: dict) -> dict:
        return {"y": inputs["x"] + 1}

    def evaluator(run, example):
        return {"key": "score", "score": 1.0}

    next_manager = await manager.awith_predictions_and_evaluators(target, [evaluator])
    assert not hasattr(manager, "_evaluation_feedback_executor")
    collected = [row async for row in next_manager.aget_results()]

    assert len(collected) == 1
    assert feedback_done.is_set(), "feedback submission must finish before iteration completes"
    assert len(recorded_executors) == 1
    assert recorded_executors[0]._shutdown is True


async def test_awith_predictions_and_evaluators_shuts_down_executor_on_error():
    """Errors during evaluation still shut down the feedback executor cleanly."""
    from types import SimpleNamespace

    from langsmith.evaluation._arunner import _AsyncExperimentManager
    from langsmith.evaluation.evaluator import EvaluationResult

    examples = [
        ls_schemas.Example(
            id=uuid.uuid4(),
            dataset_id=uuid.uuid4(),
            inputs={"x": i},
            outputs={"y": i + 1},
            created_at=datetime.now(tz=timezone.utc),
        )
        for i in range(2)
    ]

    recorded_executors = []
    fake_client = MagicMock()
    fake_client.create_feedback = MagicMock()
    fake_client._select_eval_results = lambda resp: (
        [EvaluationResult(**r) if isinstance(r, dict) else r for r in resp["results"]]
        if isinstance(resp, dict)
        else [EvaluationResult(**resp) if isinstance(resp, dict) else resp]
    )
    fake_client.list_dataset_versions = MagicMock(return_value=[])
    fake_client.list_dataset_splits = MagicMock(return_value=[])
    fake_client.update_project = MagicMock()

    def _log_eval_feedback(eval_resp, run, source_info=None, project_id=None, *, _executor=None):
        recorded_executors.append(_executor)
        return []

    fake_client._log_evaluation_feedback = _log_eval_feedback

    experiment = SimpleNamespace(
        id=uuid.uuid4(),
        name="exp-test",
        metadata={},
    )
    manager = _AsyncExperimentManager(
        examples,
        client=fake_client,
        experiment=experiment,
        upload_runs=True,
        disable_evaluator_tracing=True,
        error_handling="log",
    )

    async def target(inputs: dict) -> dict:
        return {"y": inputs["x"] + 1}

    async def failing_evaluator(run, example):
        if example.inputs["x"] == 1:
            raise BaseException("abort evaluation")
        return {"key": "score", "score": 1.0}

    next_manager = await manager.awith_predictions_and_evaluators(target, [failing_evaluator], max_concurrency=1)
    with pytest.raises(BaseException, match="abort evaluation"):
        _ = [row async for row in next_manager.aget_results()]

    assert len(recorded_executors) == 1
    assert recorded_executors[0]._shutdown is True
