"""Unit tests verifying that `langsmith.trace` propagates OTel span context."""

from __future__ import annotations

from unittest import mock

import pytest
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter
from opentelemetry.trace import (
    INVALID_SPAN_CONTEXT,
    get_current_span,
)

import langsmith as ls
from langsmith._internal._otel_utils import (
    get_otel_span_id_from_uuid,
    get_otel_trace_id_from_uuid,
)


def _make_otel_client() -> ls.Client:
    session = mock.MagicMock()
    session.request = mock.Mock()
    client = ls.Client(
        api_url="http://localhost:1984",
        api_key="test-key",
        session=session,
        auto_batch_tracing=False,
    )
    client.otel_exporter = object()  # type: ignore[assignment]
    return client


def _make_tracer() -> tuple[TracerProvider, InMemorySpanExporter]:
    exporter = InMemorySpanExporter()
    provider = TracerProvider()
    provider.add_span_processor(SimpleSpanProcessor(exporter))
    return provider, exporter


def test_sync_trace_propagates_and_restores_otel_context() -> None:
    client = _make_otel_client()
    provider, exporter = _make_tracer()
    tracer = provider.get_tracer("test-sync")

    with ls.tracing_context(enabled=True, client=client):
        with ls.trace("outer", client=client) as outer_run:
            with tracer.start_as_current_span("otel-outer-child"):
                pass
            with ls.trace("inner", client=client) as inner_run:
                with tracer.start_as_current_span("otel-inner-child"):
                    pass
            # Inner exit must restore the outer run's OTel context.
            restored = get_current_span().get_span_context()
            assert restored.trace_id == get_otel_trace_id_from_uuid(outer_run.trace_id)
            assert restored.span_id == get_otel_span_id_from_uuid(outer_run.id)

    assert get_current_span().get_span_context() == INVALID_SPAN_CONTEXT

    spans = {span.name: span for span in exporter.get_finished_spans()}
    outer_child = spans["otel-outer-child"]
    inner_child = spans["otel-inner-child"]

    assert outer_child.context.trace_id == get_otel_trace_id_from_uuid(outer_run.trace_id)
    assert outer_child.parent is not None
    assert outer_child.parent.span_id == get_otel_span_id_from_uuid(outer_run.id)

    assert inner_child.context.trace_id == get_otel_trace_id_from_uuid(inner_run.trace_id)
    assert inner_child.parent is not None
    assert inner_child.parent.span_id == get_otel_span_id_from_uuid(inner_run.id)


def test_sync_trace_restores_otel_context_on_exception() -> None:
    client = _make_otel_client()

    with pytest.raises(RuntimeError, match="boom"):
        with ls.tracing_context(enabled=True, client=client):
            with ls.trace("failing", client=client) as run:
                current = get_current_span().get_span_context()
                assert current.span_id == get_otel_span_id_from_uuid(run.id)
                raise RuntimeError("boom")

    assert get_current_span().get_span_context() == INVALID_SPAN_CONTEXT


@pytest.mark.asyncio
async def test_async_trace_propagates_and_restores_otel_context() -> None:
    client = _make_otel_client()
    provider, exporter = _make_tracer()
    tracer = provider.get_tracer("test-async")

    with ls.tracing_context(enabled=True, client=client):
        async with ls.trace("async-parent", client=client) as run:
            with tracer.start_as_current_span("otel-async-child"):
                pass

    assert get_current_span().get_span_context() == INVALID_SPAN_CONTEXT

    spans = {span.name: span for span in exporter.get_finished_spans()}
    child = spans["otel-async-child"]
    assert child.context.trace_id == get_otel_trace_id_from_uuid(run.trace_id)
    assert child.parent is not None
    assert child.parent.span_id == get_otel_span_id_from_uuid(run.id)


def test_trace_does_not_attach_otel_context_when_disabled_or_no_exporter() -> None:
    client = _make_otel_client()
    with ls.tracing_context(enabled=False, client=client):
        with ls.trace("disabled", client=client):
            assert get_current_span().get_span_context() == INVALID_SPAN_CONTEXT

    session = mock.MagicMock()
    session.request = mock.Mock()
    plain_client = ls.Client(
        api_url="http://localhost:1984",
        api_key="test-key",
        session=session,
        auto_batch_tracing=False,
    )
    with ls.tracing_context(enabled=True, client=plain_client):
        with ls.trace("no-otel", client=plain_client):
            assert get_current_span().get_span_context() == INVALID_SPAN_CONTEXT
