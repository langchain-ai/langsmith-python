"""Exercise annotation queue item paging without a running API server."""

import pytest

from langsmith import AsyncLangsmith, Langsmith
from langsmith._httpx import httpx

ITEMS_PATH = "/api/v1/platform/annotation-queues/queue-1/items"


def _page(item_id, previous_cursor):
    return {
        "items": [{"id": item_id, "item_type": "RUN"}],
        "next_cursor": None,
        "previous_cursor": previous_cursor,
    }


@pytest.mark.asyncio
@pytest.mark.parametrize("asynchronous", [False, True])
async def test_previous_cursor_walks_back_from_the_end(asynchronous):
    requests = []

    def handle(request):
        requests.append(request)
        if "cursor" in request.url.params:
            return httpx.Response(200, json=_page("item-2", None))
        return httpx.Response(200, json=_page("item-3", "before-item-3"))

    args = {"status": "needs_my_review", "direction": "backward", "page_size": 1}
    if asynchronous:
        async with AsyncLangsmith(
            api_key="test",
            base_url="https://example.test",
            http_client=httpx.AsyncClient(transport=httpx.MockTransport(handle)),
        ) as client:
            last = await client.annotation_queues.items.list("queue-1", **args)
            earlier = await client.annotation_queues.items.list("queue-1", cursor=last.previous_cursor, **args)
    else:
        with Langsmith(
            api_key="test",
            base_url="https://example.test",
            http_client=httpx.Client(transport=httpx.MockTransport(handle)),
        ) as client:
            last = client.annotation_queues.items.list("queue-1", **args)
            earlier = client.annotation_queues.items.list("queue-1", cursor=last.previous_cursor, **args)

    assert "previous_cursor" in type(last).model_fields
    assert [item.id for item in last.items] == ["item-3"]
    assert last.previous_cursor == "before-item-3"
    assert [item.id for item in earlier.items] == ["item-2"]
    assert earlier.previous_cursor is None

    sent = {"status": "needs_my_review", "direction": "backward", "page_size": "1"}
    assert [request.url.path for request in requests] == [ITEMS_PATH, ITEMS_PATH]
    assert [dict(request.url.params) for request in requests] == [
        sent,
        {**sent, "cursor": "before-item-3"},
    ]
