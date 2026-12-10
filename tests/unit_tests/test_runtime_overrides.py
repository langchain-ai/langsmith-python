"""Tests for langsmith runtime overrides."""

import asyncio
import contextvars

import pytest

import langsmith
from langsmith._internal import _aiter as aitertools
from langsmith._runtime_overrides import (
    RuntimeOverrides,
    get_runtime_overrides,
    set_runtime_overrides,
)


@pytest.fixture(autouse=True)
def reset_overrides():
    set_runtime_overrides()
    yield
    set_runtime_overrides()


async def test_default_aio_to_thread_runs_in_executor():
    """Without any override, aio_to_thread should run func in a thread."""
    import threading

    main_thread_id = threading.get_ident()
    captured_thread_id = None

    def sync_func(x):
        nonlocal captured_thread_id
        captured_thread_id = threading.get_ident()
        return x * 2

    result = await aitertools.aio_to_thread(contextvars.copy_context(), sync_func, 5)
    assert result == 10
    assert captured_thread_id is not None
    assert captured_thread_id != main_thread_id


async def test_override_is_invoked():
    """When an override is set, it should be called instead of the default."""
    calls = []

    async def my_override(default_aio_to_thread, ctx, func, /, *args, **kwargs):
        calls.append((ctx, func, args, kwargs))
        return ctx.run(func, *args, **kwargs)

    set_runtime_overrides(aio_to_thread=my_override)

    def sync_func(x, y=1):
        return x + y

    ctx = contextvars.copy_context()
    result = await aitertools.aio_to_thread(ctx, sync_func, 5, y=3)
    assert result == 8
    assert len(calls) == 1
    assert calls[0][0] is ctx
    assert calls[0][1] is sync_func
    assert calls[0][2] == (5,)
    assert calls[0][3] == {"y": 3}


async def test_override_does_not_use_run_in_executor():
    """Override should run in the calling thread (for runtimes like Temporal)."""
    import threading

    main_thread_id = threading.get_ident()
    captured_thread_id = None

    async def my_override(default_aio_to_thread, ctx, func, /, *args, **kwargs):
        return ctx.run(func, *args, **kwargs)

    set_runtime_overrides(aio_to_thread=my_override)

    def sync_func(x):
        nonlocal captured_thread_id
        captured_thread_id = threading.get_ident()
        return x * 2

    result = await aitertools.aio_to_thread(contextvars.copy_context(), sync_func, 5)
    assert result == 10
    assert captured_thread_id == main_thread_id


async def test_override_receives_explicit_ctx():
    """Override should receive the Context passed through aio_to_thread."""
    received_ctx = None

    async def my_override(default_aio_to_thread, ctx, func, /, *args, **kwargs):
        nonlocal received_ctx
        received_ctx = ctx
        return ctx.run(func, *args, **kwargs)

    set_runtime_overrides(aio_to_thread=my_override)

    ctx = contextvars.copy_context()

    def sync_func():
        return "ok"

    await aitertools.aio_to_thread(ctx, sync_func)
    assert received_ctx is ctx


async def test_reset_to_default():
    """Calling set_runtime_overrides() with no args resets to defaults."""

    async def my_override(default_aio_to_thread, ctx, func, /, *args, **kwargs):
        return "overridden"

    set_runtime_overrides(aio_to_thread=my_override)
    result = await aitertools.aio_to_thread(contextvars.copy_context(), lambda: "x")
    assert result == "overridden"

    set_runtime_overrides()
    result = await aitertools.aio_to_thread(contextvars.copy_context(), lambda: "x")
    assert result == "x"


async def test_override_propagates_exceptions():
    """Exceptions from the override should propagate."""

    class MyError(Exception):
        pass

    async def my_override(default_aio_to_thread, ctx, func, /, *args, **kwargs):
        raise MyError("boom")

    set_runtime_overrides(aio_to_thread=my_override)

    with pytest.raises(MyError, match="boom"):
        await aitertools.aio_to_thread(contextvars.copy_context(), lambda: "never")


def test_get_runtime_overrides_returns_instance():
    overrides = get_runtime_overrides()
    assert isinstance(overrides, RuntimeOverrides)
    assert overrides.aio_to_thread is None


def test_set_runtime_overrides_updates_instance():
    async def my_override(default_aio_to_thread, ctx, func, /, *args, **kwargs):
        return ctx.run(func, *args, **kwargs)

    set_runtime_overrides(aio_to_thread=my_override)
    overrides = get_runtime_overrides()
    assert overrides.aio_to_thread is my_override


def test_set_runtime_overrides_exposed_at_top_level():
    assert langsmith.set_runtime_overrides is set_runtime_overrides


_REQUEST_ID: contextvars.ContextVar[str] = contextvars.ContextVar("request_id", default="")


@pytest.mark.parametrize("override", [True, False])
async def test_async_trace_context_propagates(override: bool, monkeypatch: pytest.MonkeyPatch):
    """Async trace() and @traceable keep parent/child linkage and contextvars,
    with or without an override registered. With a batching client, run writes
    stay on the event loop rather than going through the default executor."""
    from unittest.mock import MagicMock

    from langsmith import Client, get_current_run_tree, trace, traceable, tracing_context

    if override:

        async def my_override(default_aio_to_thread, ctx, func, /, *args, **kwargs):
            return ctx.run(func, *args, **kwargs)

        set_runtime_overrides(aio_to_thread=my_override)

    loop = asyncio.get_running_loop()
    executor_calls: list = []
    run_in_executor = loop.run_in_executor

    def spy_run_in_executor(executor, func, *args):
        executor_calls.append(func)
        return run_in_executor(executor, func, *args)

    monkeypatch.setattr(loop, "run_in_executor", spy_run_in_executor)
    client = Client(session=MagicMock(), api_key="test", auto_batch_tracing=True)
    parents = {}

    @traceable
    async def child() -> str:
        run = get_current_run_tree()
        assert run is not None
        parents["child"] = run.parent_run_id
        return _REQUEST_ID.get()

    with tracing_context(enabled=True, client=client):
        assert get_current_run_tree() is None
        _REQUEST_ID.set("request-1")
        async with trace(name="outer", inputs={"step": "outer"}) as outer:
            assert get_current_run_tree() is not None
            assert get_current_run_tree().id == outer.id
            async with trace(name="inner", inputs={"step": "inner"}) as inner:
                assert get_current_run_tree() is not None
                assert get_current_run_tree().id == inner.id
                assert inner.parent_run_id == outer.id
                assert await child() == "request-1"
                assert parents["child"] == inner.id
                assert get_current_run_tree().id == inner.id
            assert get_current_run_tree().id == outer.id
            assert _REQUEST_ID.get() == "request-1"
        assert get_current_run_tree() is None

    assert executor_calls == []


async def test_traceable_uses_override():
    """A traceable async function should route through the override."""
    from unittest.mock import MagicMock

    from langsmith import traceable

    from langsmith import Client

    overridden: list = []

    async def my_override(default_aio_to_thread, ctx, func, /, *args, **kwargs):
        overridden.append(getattr(func, "func", func).__name__)
        return ctx.run(func, *args, **kwargs)

    set_runtime_overrides(aio_to_thread=my_override)

    # Batched writes alone would stay on the event loop; the override still
    # gets building and ending the run, as it may need to run them specially.
    mock_client = Client(session=MagicMock(), api_key="test", auto_batch_tracing=True)

    @traceable(client=mock_client)
    async def my_async_fn(x: int) -> int:
        return x + 1

    with langsmith.tracing_context(enabled=True):
        result = await my_async_fn(1)

    assert result == 2
    assert overridden[0] == "_setup_run"
    assert len(overridden) == 2


async def test_override_can_delegate_to_default():
    """Override can delegate to the default implementation for fallback."""
    import threading

    main_thread_id = threading.get_ident()
    default_thread_id = None
    received_default = None

    async def my_override(default_aio_to_thread, ctx, func, /, *args, **kwargs):
        nonlocal received_default
        received_default = default_aio_to_thread
        # Delegate to the default implementation
        return await default_aio_to_thread(ctx, func, *args, **kwargs)

    set_runtime_overrides(aio_to_thread=my_override)

    def sync_func(x):
        nonlocal default_thread_id
        default_thread_id = threading.get_ident()
        return x * 3

    result = await aitertools.aio_to_thread(contextvars.copy_context(), sync_func, 5)
    assert result == 15
    assert received_default is not None
    # Default implementation runs in a separate thread
    assert default_thread_id is not None
    assert default_thread_id != main_thread_id
