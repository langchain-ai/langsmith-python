"""How the sandbox clients use the ``langsmith.Client`` they wrap.

A sandbox client holds a main LangSmith client: one passed in, or one it
constructs. Without an API key of its own it takes the endpoint, workspace and
credentials from that client, reading the client's current auth headers for
every request and connect, so a ``langsmith auth login`` profile works as it
does for the main client.
"""

from __future__ import annotations

import atexit
import logging
import threading
from collections.abc import AsyncGenerator, Callable, Generator, Mapping
from typing import TYPE_CHECKING, Any, Optional, Union
from urllib.parse import urlsplit

from langsmith._httpx import httpx
from langsmith._internal import _openapi_auth, _profiles
from langsmith.client import Client, _get_openapi_base_url

if TYPE_CHECKING:
    from langsmith.async_client import AsyncClient

logger = logging.getLogger(__name__)

_DEFAULT_PORTS = {"http": 80, "https": 443}
_WS_SCHEMES = {"ws": "http", "wss": "https"}
# A request or client that already carries one of these authenticates itself.
_AUTH_HEADER_NAMES = frozenset({"authorization", "x-api-key", "x-service-key"})
_CREDENTIAL_HEADER_NAMES = frozenset({"authorization", "x-api-key"})
_WORKSPACE_HEADER = "x-tenant-id"
_SANDBOX_API_SUFFIX = "/v2/sandboxes"

Origin = tuple[str, str, int]


def url_origin(url: str) -> Optional[Origin]:
    """Return ``(scheme, host, port)`` of ``url``, treating ``ws(s)`` as ``http(s)``."""
    try:
        parts = urlsplit(url)
        scheme = _WS_SCHEMES.get(parts.scheme.lower(), parts.scheme.lower())
        port = parts.port or _DEFAULT_PORTS.get(scheme)
    except ValueError:
        return None
    if not parts.hostname or port is None:
        return None
    return (scheme, parts.hostname.lower(), port)


def has_auth_header(headers: Optional[Mapping[str, str]]) -> bool:
    return any(name.lower() in _AUTH_HEADER_NAMES and bool(value) for name, value in (headers or {}).items())


def sandbox_api_endpoint(api_url: str) -> str:
    """Sandbox API endpoint of the deployment at ``api_url``."""
    return f"{_get_openapi_base_url(api_url)}/api{_SANDBOX_API_SUFFIX}"


def api_root(sandbox_endpoint: str) -> str:
    """API root of a sandbox endpoint, without the ``/v2/sandboxes`` suffix."""
    if sandbox_endpoint.endswith(_SANDBOX_API_SUFFIX):
        return _get_openapi_base_url(sandbox_endpoint[: -len(_SANDBOX_API_SUFFIX)])
    return sandbox_endpoint


class AsyncClientAdapter:
    """A ``langsmith.AsyncClient``, presented the way the sandbox code uses a ``langsmith.Client``.

    The sandbox code needs the wrapped client's URL, its generated API clients
    (for their HTTP transports) and its current auth headers, from sync and
    async callers alike. The async client only offers the async half, so the
    sync half is built here on first use.
    """

    def __init__(self, client: AsyncClient) -> None:
        self.async_client = client

    @property
    def api_url(self) -> str:
        return self.async_client._api_url

    def _get_langsmith_api(self) -> _openapi_auth.AsyncClient:
        return self.async_client._langsmith_api

    def _get_langsmith_api_sync(self) -> _openapi_auth.SyncClient:
        """A sync generated client on the async client's deployment, for ``to_sync()`` sandbox clients.

        Kept on the async client, which closes it in ``aclose()``.
        """
        client = self.async_client
        if client._langsmith_api_sync is None:
            client._langsmith_api_sync = _openapi_auth.SyncClient(
                header_provider=self._current_openapi_headers,
                api_key=client._api_key,
                tenant_id=client._workspace_id,
                base_url=_get_openapi_base_url(client._api_url),
                timeout=client._client.timeout,
                default_headers=_openapi_auth._normalize_headers(client._compute_headers()) or None,
            )
        return client._langsmith_api_sync

    def _current_openapi_headers(self) -> dict[str, str]:
        """The async client's current headers for a sync caller; renewing a profile token blocks."""
        client = self.async_client
        if not client._api_key and client._profile_auth is not None:
            client._profile_auth_headers = client._profile_auth.get_auth_headers()
            client._oauth_access_token = client._profile_auth.oauth_access_token
        return _openapi_auth._normalize_headers(client._compute_headers())

    async def _aget_openapi_headers(self) -> dict[str, str]:
        return await self.async_client._current_openapi_headers()


# What a sandbox client works through: a ``langsmith.Client``, or an adapted ``langsmith.AsyncClient``.
WrappedClient = Union[Client, AsyncClientAdapter]


def wrap_client(client: Any) -> Any:
    """Adapt a ``langsmith.AsyncClient``; a ``langsmith.Client`` (or nothing) is returned as is."""
    from langsmith.async_client import AsyncClient

    return AsyncClientAdapter(client) if isinstance(client, AsyncClient) else client


class ClientSandboxAuth(httpx.Auth):
    """Signs sandbox requests with the wrapped ``langsmith.Client``'s credentials.

    The client's auth and workspace headers are read for every HTTP request and
    every WebSocket or tunnel connect: a profile's OAuth token lives a few
    minutes, so none is kept. They are only sent to the client's own LangSmith
    origin and to the data plane URLs that its control plane returned, and
    never replace auth the caller set.
    """

    def __init__(self, client: WrappedClient, *, api_origin: Origin) -> None:
        self._client = client
        self._origins: set[Origin] = {api_origin}
        self._origins_lock = threading.Lock()

    def trusts(self, url: Optional[str]) -> bool:
        origin = url_origin(url) if url else None
        with self._origins_lock:
            return origin is not None and origin in self._origins

    def trust_dataplane_url(self, url: Optional[str]) -> None:
        """Allow a data plane URL that the control plane returned."""
        origin = url_origin(url) if url else None
        if origin is not None:
            with self._origins_lock:
                self._origins.add(origin)

    def _applies(self, url: str, existing: Optional[Mapping[str, str]]) -> bool:
        return not has_auth_header(existing) and self.trusts(url)

    @staticmethod
    def _select(client_headers: Mapping[str, str], existing: Optional[Mapping[str, str]]) -> dict[str, str]:
        """Keep the client's credential, and its workspace unless the caller chose one."""
        credential = {
            name: value for name, value in client_headers.items() if name.lower() in _CREDENTIAL_HEADER_NAMES and value
        }
        if not credential:
            return {}
        if not any(name.lower() == _WORKSPACE_HEADER for name in existing or {}):
            credential.update(
                {name: value for name, value in client_headers.items() if name.lower() == _WORKSPACE_HEADER and value}
            )
        return credential

    def headers_for(self, url: str, existing: Optional[Mapping[str, str]] = None) -> dict[str, str]:
        """Return the client's current auth headers for a request to ``url``.

        The client renews an expiring profile token first, which can block on
        the network. Empty when ``url`` is not one of the client's origins or
        ``existing`` already authenticates the request.
        """
        if not self._applies(url, existing):
            return {}
        return self._select(self._client._current_openapi_headers(), existing)

    async def aheaders_for(self, url: str, existing: Optional[Mapping[str, str]] = None) -> dict[str, str]:
        """``headers_for`` for async callers; the client renews a token on a worker thread."""
        if not self._applies(url, existing):
            return {}
        return self._select(await self._client._aget_openapi_headers(), existing)

    def sync_auth_flow(self, request: httpx.Request) -> Generator[httpx.Request, httpx.Response, None]:
        request.headers.update(self.headers_for(str(request.url), request.headers))
        yield request

    async def async_auth_flow(self, request: httpx.Request) -> AsyncGenerator[httpx.Request, httpx.Response]:
        request.headers.update(await self.aheaders_for(str(request.url), request.headers))
        yield request


def _ws_client_auth(client: Any) -> Optional[ClientSandboxAuth]:
    # A sandbox client with an API key of its own sends that.
    client_auth = None if client._api_key else getattr(client, "_client_auth", None)
    return client_auth if isinstance(client_auth, ClientSandboxAuth) else None


def client_ws_headers(client: Any, url: str, headers: Optional[Mapping[str, str]]) -> Optional[Mapping[str, str]]:
    """Add the wrapped client's current auth to the headers of a WebSocket handshake to ``url``."""
    client_auth = _ws_client_auth(client)
    if client_auth is None:
        return headers
    return {**client_auth.headers_for(url, headers), **(headers or {})} or None


async def aclient_ws_headers(
    client: Any, url: str, headers: Optional[Mapping[str, str]]
) -> Optional[Mapping[str, str]]:
    """``client_ws_headers`` for async callers."""
    client_auth = _ws_client_auth(client)
    if client_auth is None:
        return headers
    return {**await client_auth.aheaders_for(url, headers), **(headers or {})} or None


def _client_auth(client: WrappedClient, base_url: str, credentials_url: str) -> Optional[ClientSandboxAuth]:
    """Auth for ``base_url`` from ``client``, refused when its credentials belong to another origin."""
    origin = url_origin(credentials_url)
    if origin is None or url_origin(base_url) != origin:
        logger.warning(
            "Not using the LangSmith client's credentials for sandboxes: they belong to %s, which is not "
            "the origin of the sandbox endpoint %s. Pass api_key, or point the endpoint at that deployment.",
            credentials_url,
            base_url,
        )
        return None
    return ClientSandboxAuth(client, api_origin=origin)


def _internal_client(**kwargs: Any) -> Client:
    """Construct the ``langsmith.Client`` a sandbox client keeps for itself.

    It only carries sandbox requests, and resources taken from the sandbox
    client (``.boxes``, ``.snapshots``, ...) may outlive the sandbox client, so
    nothing here may need closing for the process to stay clean once it is
    dropped: no tracing thread, no share in the process-wide prompt cache, and
    no exit handler pinning its session (``Client`` also closes the session
    when it is collected). ``close()`` still releases it at once.
    """
    client = Client(auto_batch_tracing=False, disable_prompt_cache=True, **kwargs)
    handler, client._atexit_handler = client._atexit_handler, None
    if handler is not None:
        atexit.unregister(handler)
    return client


def resolve_client(
    *,
    api_endpoint: Optional[str],
    api_key: Optional[str],
    headers: Optional[Mapping[str, str]],
    client: Optional[WrappedClient],
    default_endpoint: Callable[[], str],
) -> tuple[str, WrappedClient, Optional[ClientSandboxAuth]]:
    """Resolve a sandbox client's endpoint, the main client it wraps, and whether that client signs requests.

    ``api_key`` is the sandbox client's own key (argument, or environment when
    no client was passed). With one, or with default ``headers`` that carry
    auth, requests are signed as before and the main client only carries them.
    Otherwise the main client signs them, unless the sandbox endpoint is not on
    the origin its credentials belong to: they are not sent to an endpoint that
    was pointed elsewhere.
    """
    own_auth = bool(api_key) or has_auth_header(headers)
    if client is not None:
        base_url = (api_endpoint or sandbox_api_endpoint(client.api_url)).rstrip("/")
        return base_url, client, None if own_auth else _client_auth(client, base_url, client.api_url)
    if own_auth:
        base_url = (api_endpoint or default_endpoint()).rstrip("/")
        return base_url, _internal_client(api_key=api_key, api_url=api_root(base_url)), None

    # No key: the main client resolves the environment and the profile itself.
    client = _internal_client()
    config = _profiles.load_profile_client_config()
    has_credentials = config.has_oauth or bool(
        config.api_key or config.api_key_env or config.api_key_cmd or config.secret_store
    )
    if not has_credentials:
        return (api_endpoint or default_endpoint()).rstrip("/"), client, None
    # Whatever credentials the client found came from the profile.
    profile_api_url = config.api_url or _profiles.DEFAULT_API_URL
    base_url = (api_endpoint or sandbox_api_endpoint(client.api_url)).rstrip("/")
    return base_url, client, _client_auth(client, base_url, profile_api_url)
