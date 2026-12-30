"""Tracing wrappers for the official ``mcp`` Python package (``mcp>=2``)."""

from __future__ import annotations

import contextvars
import functools
import hashlib
import logging
from collections.abc import Awaitable, Callable, Mapping
from typing import Any, Optional, TypeVar, Union, cast

from langsmith import run_helpers
from langsmith import utils as ls_utils
from langsmith.run_trees import LANGSMITH_DOTTED_ORDER, RunTree

logger = logging.getLogger(__name__)

# The only _meta keys read from a client: the parent's dotted order and baggage,
# the pair RunTree.to_headers() writes and RunTree.from_headers() parses.
_TRACE_META_KEYS = (LANGSMITH_DOTTED_ORDER, "baggage")
_WRAPPED = "__langsmith_mcp_wrapped__"
_AUTO_WRAPPED = "__langsmith_mcp_auto_wrapped__"
_TOOL_ERROR = "MCP tool returned an error"
_METADATA = {"ls_integration": "mcp"}

# The tool calls already being traced in this context, as (caller id, tool name,
# arguments id). mcp.Client.call_tool forwards the same name and arguments object
# to its session, and wrap_mcp_client can sit on top of configure_mcp, so those
# forwards must not record a second run. Any other call on the same client or
# session, such as one made from a result resolver, is a new call and is traced.
_TRACED_CALLS: contextvars.ContextVar[frozenset[tuple[int, str, int]]] = contextvars.ContextVar(
    "langsmith_mcp_traced_calls", default=frozenset()
)
_auto_distributed_tracing = False

ClientT = TypeVar("ClientT")
ServerT = TypeVar("ServerT")


def wrap_mcp_client(client: ClientT, *, distributed_tracing: bool = False) -> ClientT:
    """Trace each tool call an MCP client makes.

    Each ``call_tool`` becomes a ``tool`` run, nested under the current trace when
    there is one.

    Args:
        client: An ``mcp.Client`` or ``mcp.ClientSession``. It is changed in place
            and returned.
        distributed_tracing: Send the run's trace context to the server in the
            request's ``_meta`` field, so a server wrapped with `wrap_mcp_server`
            and ``distributed_tracing=True`` continues the same trace. The context
            includes the project, tags and metadata, so only turn it on for
            servers you own.

    Returns:
        The same client.

    Example:
        >>> from mcp import Client  # doctest: +SKIP
        >>> from langsmith.integrations.mcp import wrap_mcp_client
        >>> async with Client("http://localhost:8000/mcp") as client:  # doctest: +SKIP
        ...     client = wrap_mcp_client(client, distributed_tracing=True)
        ...     await client.call_tool("get_weather", {"city": "Paris"})
    """
    original = client.call_tool  # type: ignore[attr-defined]
    # Only an explicit wrapper on this instance counts; configure_mcp's class patch
    # does not, so an explicit distributed_tracing setting still applies.
    if getattr(getattr(client, "__dict__", {}).get("call_tool"), _WRAPPED, False):
        return client

    @functools.wraps(original)
    async def call_tool(
        name: str,
        arguments: Optional[dict[str, Any]] = None,
        *args: Any,
        meta: Optional[Mapping[str, Any]] = None,
        **kwargs: Any,
    ) -> Any:
        return await _traced_call_tool(
            client,
            lambda meta: original(name, arguments, *args, meta=meta, **kwargs),
            name,
            arguments,
            meta,
            distributed_tracing,
        )

    setattr(call_tool, _WRAPPED, True)
    client.call_tool = call_tool  # type: ignore[attr-defined]
    return client


def configure_mcp(*, distributed_tracing: bool = False) -> bool:
    """Trace every MCP client and server in this process, with no wrapping.

    Patches the ``mcp`` package in place, so clients and servers created before
    or after this call are traced: each ``call_tool`` on an ``mcp.Client`` or
    ``mcp.ClientSession``, and each ``tools/call`` an ``MCPServer`` or low-level
    ``Server`` runs, becomes a ``tool`` run, as with `wrap_mcp_client` and
    `wrap_mcp_server`. Servers get tracing when they are created, so call this
    before creating them.

    Args:
        distributed_tracing: Applied to every client and server, as in
            `wrap_mcp_client` and `wrap_mcp_server`. Only turn it on when you own
            both the clients and the servers.

    Returns:
        ``True`` if ``mcp`` was patched, ``False`` if ``mcp>=2`` isn't installed.

    Example:
        >>> from langsmith.integrations.mcp import configure_mcp
        >>> configure_mcp()  # doctest: +SKIP
    """
    global _auto_distributed_tracing
    try:
        from mcp.client.client import Client
        from mcp.client.session import ClientSession
        from mcp.server.lowlevel.server import Server
    except ImportError:
        logger.warning("configure_mcp needs mcp>=2 installed.")
        return False

    _auto_distributed_tracing = distributed_tracing
    for cls in (Client, ClientSession):
        _patch_call_tool(cls)
    _patch_server_init(Server)
    return True


def _client_session_types() -> tuple[type, ...]:
    try:
        from mcp.client.session import ClientSession
    except ImportError:
        return ()
    return (ClientSession,)


def _server_types() -> tuple[type, ...]:
    try:
        from mcp.server.lowlevel.server import Server
        from mcp.server.mcpserver import MCPServer
    except ImportError:
        return ()
    return (MCPServer, Server)


def _patch_call_tool(cls: type) -> None:
    original = cls.call_tool  # type: ignore[attr-defined]
    if getattr(original, _AUTO_WRAPPED, False):
        return

    @functools.wraps(original)
    async def call_tool(
        self: Any,
        name: str,
        arguments: Optional[dict[str, Any]] = None,
        *args: Any,
        meta: Optional[Mapping[str, Any]] = None,
        **kwargs: Any,
    ) -> Any:
        return await _traced_call_tool(
            self,
            lambda meta: original(self, name, arguments, *args, meta=meta, **kwargs),
            name,
            arguments,
            meta,
            _auto_distributed_tracing,
        )

    setattr(call_tool, _AUTO_WRAPPED, True)
    cls.call_tool = call_tool  # type: ignore[attr-defined]


def _patch_server_init(cls: type) -> None:
    original = cls.__init__  # type: ignore[misc]
    if getattr(original, _AUTO_WRAPPED, False):
        return

    @functools.wraps(original)
    def __init__(self: Any, *args: Any, **kwargs: Any) -> None:
        original(self, *args, **kwargs)
        middleware = getattr(self, "middleware", None)
        if isinstance(middleware, list) and not any(isinstance(m, _ToolTracingMiddleware) for m in middleware):
            # None: follow configure_mcp's setting, read on each call.
            middleware.append(_ToolTracingMiddleware(None))

    setattr(__init__, _AUTO_WRAPPED, True)
    cls.__init__ = __init__  # type: ignore[misc]


async def _traced_call_tool(
    caller: Any,
    send: Callable[[Optional[Mapping[str, Any]]], Awaitable[Any]],
    name: str,
    arguments: Optional[dict[str, Any]],
    meta: Optional[Mapping[str, Any]],
    distributed_tracing: bool,
) -> Any:
    traced = _TRACED_CALLS.get()
    if (id(caller), name, id(arguments)) in traced:
        return await send(meta)
    callers = {id(caller)}
    if not isinstance(caller, _client_session_types()):
        # An mcp.Client sends through its session, which is traced as the same call.
        try:
            callers.add(id(caller.session))
        except Exception:
            pass
    token = _TRACED_CALLS.set(traced | {(c, name, id(arguments)) for c in callers})
    try:
        with run_helpers.trace(
            name=name,
            run_type="tool",
            inputs={"name": name, "arguments": arguments or {}},
            metadata=_METADATA,
        ) as run:
            if distributed_tracing and ls_utils.tracing_is_enabled() is True:
                meta = {**(meta or {}), **run.to_headers()}
            result = await send(meta)
            _end_run(run, result)
            return result
    finally:
        _TRACED_CALLS.reset(token)


def wrap_mcp_server(server: ServerT, *, distributed_tracing: bool = False) -> ServerT:
    """Trace each tool an MCP server runs.

    Adds a middleware to an ``MCPServer`` or a low-level
    ``mcp.server.lowlevel.Server``. Each ``tools/call`` becomes a ``tool`` run
    with the tool's arguments as inputs and its result as outputs. On stateful
    streamable HTTP, a run that starts its own trace gets a ``thread_id``
    derived from the session, so a session's calls group into one thread. When
    the run continues a client's trace, the client's trace owns the thread.

    Args:
        server: An ``MCPServer`` or low-level ``Server``. It is changed in place
            and returned. To trace a server from another framework built on
            ``mcp``, such as FastMCP, call `configure_mcp` before creating it.
        distributed_tracing: Continue the caller's trace when the request carries
            LangSmith trace context in ``_meta``. Off by default, so a client
            can't place the server's runs in another trace or project. Turn it on
            when you own the clients too.

    Returns:
        The same server.

    Example:
        >>> from mcp.server.mcpserver import MCPServer  # doctest: +SKIP
        >>> from langsmith.integrations.mcp import wrap_mcp_server
        >>> mcp = wrap_mcp_server(MCPServer("weather"), distributed_tracing=True)  # doctest: +SKIP
    """
    # Other frameworks, such as FastMCP, also expose a ``middleware`` list but call
    # it with their own context type, so only the mcp server classes are accepted.
    middleware = getattr(server, "middleware", None)
    if not isinstance(server, _server_types()) or not isinstance(middleware, list):
        raise TypeError(
            "wrap_mcp_server expects an mcp>=2 MCPServer or lowlevel Server. "
            "For other servers built on mcp, such as FastMCP, call configure_mcp() "
            "before creating the server."
        )
    existing = next((m for m in middleware if isinstance(m, _ToolTracingMiddleware)), None)
    if existing is None:
        middleware.append(_ToolTracingMiddleware(distributed_tracing))
    elif existing.distributed_tracing is None:
        # configure_mcp installed it; an explicit setting takes precedence.
        existing.distributed_tracing = distributed_tracing
    return server


class _ToolTracingMiddleware:
    """Server middleware that records each ``tools/call`` as a LangSmith run."""

    def __init__(self, distributed_tracing: Optional[bool]) -> None:
        # None means configure_mcp installed this middleware: use its setting.
        self.distributed_tracing = distributed_tracing

    async def __call__(self, ctx: Any, call_next: Callable[[Any], Awaitable[Any]]) -> Any:
        if ctx.method != "tools/call":
            return await call_next(ctx)
        params = ctx.params if isinstance(ctx.params, Mapping) else {}
        name = params.get("name")
        arguments = params.get("arguments")
        name = name if isinstance(name, str) else "tools/call"
        distributed_tracing = (
            _auto_distributed_tracing if self.distributed_tracing is None else self.distributed_tracing
        )
        parent = (distributed_tracing and _trace_parent(ctx.meta)) or None
        thread_id = None if parent else _session_thread_id(ctx)
        with run_helpers.trace(
            name=name,
            run_type="tool",
            inputs={
                "name": name,
                "arguments": arguments if isinstance(arguments, Mapping) else {},
            },
            metadata={**_METADATA, "thread_id": thread_id} if thread_id else _METADATA,
            # The parent comes only from the request: an in-process transport can
            # leak the client's context into the handler, which must not decide it.
            parent=parent or "ignore",
        ) as run:
            result = await call_next(ctx)
            _end_run(run, result)
            return result


def _session_thread_id(ctx: Any) -> Optional[str]:
    """Return a thread id for the server-issued session this request belongs to.

    Only a session the server issued counts, so stateless and stdio requests get
    none and a client can't pick its thread. The id is hashed because a live
    session id can be enough to act within that session.
    """
    connection = getattr(getattr(ctx, "session", None), "_connection", None)
    session_id = getattr(connection, "session_id", None)
    if not isinstance(session_id, str) or not session_id:
        return None
    return hashlib.sha256(session_id.encode()).hexdigest()[:32]


def _trace_parent(meta: Any) -> Optional[dict[str, str]]:
    """Return the LangSmith trace headers a client sent in ``_meta``, if any.

    The headers are client input, so ones that don't parse are ignored and the
    tool call runs in a new trace instead of failing. They are parsed in a copied
    context because parsing sets the distributed parent, which ``trace`` must
    only set after it saves the caller's context.
    """
    if not isinstance(meta, Mapping):
        return None
    headers = {key: value for key in _TRACE_META_KEYS if isinstance(value := meta.get(key), str)}
    if LANGSMITH_DOTTED_ORDER not in headers:
        return None
    try:
        contextvars.copy_context().run(
            RunTree.from_headers, cast(Mapping[Union[str, bytes], Union[str, bytes]], headers)
        )
    except Exception:
        logger.debug("Ignoring malformed LangSmith trace context in MCP _meta")
        return None
    return headers


def _end_run(run: RunTree, result: Any) -> None:
    dump = getattr(result, "model_dump", None)
    if callable(dump):
        outputs = dump(mode="json", by_alias=True, exclude_none=True)
    elif isinstance(result, Mapping):
        outputs = dict(result)
    else:
        outputs = {"output": result}
    is_error = getattr(result, "is_error", None) or outputs.get("isError") is True
    run.end(outputs=outputs, error=_TOOL_ERROR if is_error else None)
