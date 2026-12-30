"""Verify tokens LangSmith signs for sandbox service URLs and proxy callbacks.

Requires the ``sandbox-auth`` extra: ``pip install "langsmith[sandbox-auth]"``.
"""

from __future__ import annotations

import asyncio
import base64
import binascii
import hashlib
import hmac
import ipaddress
import json
import threading
import time
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import TYPE_CHECKING, Any, Optional, Union
from urllib.parse import urlsplit

from langsmith import utils as ls_utils
from langsmith._httpx import httpx
from langsmith.sandbox._exceptions import SandboxClientError

if TYPE_CHECKING:
    from jwt import PyJWKSet

AudienceMatcher = Union[str, Callable[[str], bool]]

USER_TOKEN_HEADER = "X-Langsmith-User-Token"
CALLBACK_SIGNATURE_HEADER = "X-LangSmith-Signature-JWT"

_CALLBACK_SUBJECT = "langsmith-sandbox-callback"
_COMMAND_EXIT_SUBJECT = "langsmith-sandbox-command-exit"
# Any JOSE asymmetric algorithm; PyJWK binds the algorithm to the key the kid selects.
_USER_TOKEN_ALGORITHMS = [
    "RS256",
    "RS384",
    "RS512",
    "PS256",
    "PS384",
    "PS512",
    "ES256",
    "ES384",
    "ES512",
    "EdDSA",
]
_CALLBACK_ALGORITHMS = ["EdDSA"]
_JWKS_PATH = "/.well-known/jwks.json"
# Serves only the sandbox callback keys, below the sandbox API base.
_CALLBACK_JWKS_PATH = "/api/v2/sandboxes/jwks.json"
# Statuses meaning a LangSmith does not serve a JWKS. Versions without the
# sandbox callback JWKS answer 401: the path falls into their authenticated
# sandbox routes.
_NOT_SERVED_STATUSES = frozenset({401, 403, 404})
_JWKS_TTL_SECONDS = 300.0
# Bounds refetches when a token names a kid the cached set lacks.
_JWKS_MIN_REFRESH_SECONDS = 30.0
_LEEWAY_SECONDS = 30


class SandboxTokenVerificationError(SandboxClientError):
    """Raised when a sandbox user token or callback signature fails verification."""


@dataclass(frozen=True)
class SandboxUser:
    """The LangSmith user a service URL request was made by."""

    subject: str
    email: Optional[str]
    name: Optional[str]
    expires_at: datetime


@dataclass(frozen=True)
class SandboxCallbackIdentity:
    """The sandbox whose outbound request triggered a proxy callback."""

    tenant_id: str
    sandbox_id: str
    organization_id: Optional[str]
    ls_user_id: Optional[str]


@dataclass(frozen=True)
class SandboxCallbackRequest:
    """Snapshot of the outbound request, sent for ``full_request`` callbacks."""

    method: str
    url: str
    scheme: str
    host: str
    path: str
    query: Optional[str]
    headers: dict[str, list[str]]
    body: bytes
    body_truncated: bool


@dataclass(frozen=True)
class SandboxCallback:
    """A verified proxy callback payload."""

    host: str
    port: int
    identity: SandboxCallbackIdentity
    request: Optional[SandboxCallbackRequest]


@dataclass(frozen=True)
class SandboxCommandExitEvent:
    """A verified command-exit webhook payload."""

    event: str
    identity: SandboxCallbackIdentity
    sandbox_name: Optional[str]
    command_id: str
    status: str
    exit_code: Optional[int]
    reason: Optional[str]
    finished_at: datetime
    stdout_size_bytes: int
    stderr_size_bytes: int
    metadata: Optional[dict[str, Any]]


def _import_jwt() -> Any:
    try:
        import jwt
        from cryptography.hazmat.primitives.asymmetric import ed25519  # noqa: F401
    except ImportError as e:
        raise ImportError(
            'Verifying sandbox tokens requires the sandbox-auth extra: pip install "langsmith[sandbox-auth]"'
        ) from e
    return jwt


def _default_api_url() -> str:
    return ls_utils.get_env_var("ENDPOINT", default="https://api.smith.langchain.com")


def _origin_jwks_url(api_url: str) -> str:
    parts = urlsplit(api_url)
    return f"{parts.scheme}://{parts.netloc}{_JWKS_PATH}"


def _callback_jwks_url_for_api(api_url: str) -> str:
    from langsmith.client import _get_openapi_base_url

    return f"{_get_openapi_base_url(api_url)}{_CALLBACK_JWKS_PATH}"


def _callback_jwks_url_for_jwks(jwks_url: str) -> Optional[str]:
    parts = urlsplit(jwks_url)
    if parts.path != _JWKS_PATH or parts.query or parts.fragment:
        return None
    return f"{parts.scheme}://{parts.netloc}{_CALLBACK_JWKS_PATH}"


def _is_loopback(host: str) -> bool:
    if host == "localhost":
        return True
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False


def _check_jwks_url(url: str, allow_insecure: bool) -> None:
    parts = urlsplit(url)
    if parts.scheme == "https" or allow_insecure:
        return
    if parts.scheme == "http" and _is_loopback(parts.hostname or ""):
        return
    raise ValueError(
        f"JWKS URL must use https, got {url!r}; pass allow_insecure_jwks=True "
        "only if the network path to LangSmith is trusted"
    )


def _service_host(audience: str) -> str:
    if "://" in audience:
        host = urlsplit(audience).netloc
        if not host:
            raise ValueError(f"audience has no host: {audience!r}")
        return host
    return audience


class SandboxTokenVerifier:
    """Verifies tokens LangSmith signs for code running in or behind a sandbox.

    Keys are fetched from LangSmith's JWKS endpoint and cached.

    Example:
        verifier = SandboxTokenVerifier()

        # In an app served from a LangSmith-login service URL:
        user = verifier.verify_user_token(
            request.headers[USER_TOKEN_HEADER], audience=request.headers["Host"]
        )

        # In a proxy callback endpoint:
        callback = verifier.verify_callback(
            body=await request.body(),
            signature=request.headers[CALLBACK_SIGNATURE_HEADER],
            aud="https://example.com/sandbox-callback",
        )
    """

    def __init__(
        self,
        *,
        api_url: Optional[str] = None,
        jwks_url: Optional[str] = None,
        callback_jwks_url: Optional[str] = None,
        timeout: float = 10.0,
        allow_insecure_jwks: bool = False,
    ) -> None:
        """Initialize the verifier.

        User tokens verify against LangSmith's JWKS. Callback signatures verify
        against the sandbox callback keys, served at
        ``/api/v2/sandboxes/jwks.json``; a user token signed with one
        of those keys is refused. Against a LangSmith version that does not serve
        that list yet (HTTP 401, 403 or 404), callbacks verify against
        LangSmith's JWKS.

        Args:
            api_url: LangSmith API URL. Its origin serves the JWKS and its API
                base the callback keys. Defaults to LANGSMITH_ENDPOINT.
            jwks_url: Full JWKS URL; overrides ``api_url`` for user tokens. Without
                ``api_url`` or ``callback_jwks_url``, the callback keys are read
                from the same origin when this URL ends in
                ``/.well-known/jwks.json``, and from this URL otherwise.
            callback_jwks_url: Full URL of the sandbox callback keys.
            timeout: HTTP timeout in seconds for fetching the JWKS.
            allow_insecure_jwks: Allow fetching the JWKS over plain HTTP from a
                non-loopback host. Anyone who can tamper with that traffic can
                forge tokens this verifier accepts.
        """
        self._jwt = _import_jwt()
        if jwks_url:
            platform_url = jwks_url
        else:
            platform_url = _origin_jwks_url(api_url or _default_api_url())
        if callback_jwks_url:
            callback_url: Optional[str] = callback_jwks_url
        elif api_url or not jwks_url:
            callback_url = _callback_jwks_url_for_api(api_url or _default_api_url())
        else:
            callback_url = _callback_jwks_url_for_jwks(jwks_url)
        _check_jwks_url(platform_url, allow_insecure_jwks)
        self._jwks_url = platform_url
        self._lock = threading.Lock()
        self._platform = _JWKSCache(self._jwt, platform_url, timeout, self._lock)
        if callback_url is None:
            # No separate list: callbacks verify against the same JWKS.
            self._callbacks = self._platform
        else:
            _check_jwks_url(callback_url, allow_insecure_jwks)
            self._callbacks = _JWKSCache(self._jwt, callback_url, timeout, self._lock, fallback_url=platform_url)

    def verify_user_token(self, token: str, *, audience: str, issuer: Optional[str] = None) -> SandboxUser:
        """Verify the ``X-Langsmith-User-Token`` header of a service URL request.

        LangSmith sets this header only for service URLs that use LangSmith
        login. Code that knows it is running in a sandbox can instead trust the
        unsigned ``X-Langsmith-User-Id`` and ``X-Langsmith-User-Email`` headers,
        which the sandbox runtime strips from inbound requests and sets itself;
        verify this token when that is not guaranteed.

        Args:
            token: The header value.
            audience: The service URL host the request was sent to, such as
                ``request.headers["Host"]``. A full service URL is also accepted.
            issuer: If set, the LangSmith app URL the token must be issued by.
        """
        kid = self._kid(token, _USER_TOKEN_ALGORITHMS)
        if self._callbacks is not self._platform:
            _refuse_callback_key(*self._callbacks.key_sync(kid))
        key, _ = self._platform.key_sync(kid)
        return self._decode_user_token(token, _require_key(key, kid), audience, issuer)

    async def averify_user_token(self, token: str, *, audience: str, issuer: Optional[str] = None) -> SandboxUser:
        """Async version of :meth:`verify_user_token`."""
        kid = self._kid(token, _USER_TOKEN_ALGORITHMS)
        if self._callbacks is not self._platform:
            _refuse_callback_key(*await self._callbacks.key_async(kid))
        key, _ = await self._platform.key_async(kid)
        return self._decode_user_token(token, _require_key(key, kid), audience, issuer)

    def verify_callback(
        self,
        *,
        body: Union[bytes, str],
        signature: str,
        aud: Optional[AudienceMatcher] = None,
        issuer: Optional[str] = None,
    ) -> SandboxCallback:
        """Verify a proxy callback request and return its parsed payload.

        Args:
            body: The raw request body, exactly as received.
            signature: The ``X-LangSmith-Signature-JWT`` header value.
            aud: If set, checks the signature's audience, which is the callback
                URL as configured in the proxy config. A string must match
                exactly; a predicate is called with each audience and must
                return True for at least one.
            issuer: If set, the LangSmith OAuth issuer the signature must be
                issued by.
        """
        kid = self._kid(signature, _CALLBACK_ALGORITHMS)
        key, _ = self._callbacks.key_sync(kid)
        return self._decode_callback(signature, _require_key(key, kid), body, aud, issuer)

    async def averify_callback(
        self,
        *,
        body: Union[bytes, str],
        signature: str,
        aud: Optional[AudienceMatcher] = None,
        issuer: Optional[str] = None,
    ) -> SandboxCallback:
        """Async version of :meth:`verify_callback`."""
        kid = self._kid(signature, _CALLBACK_ALGORITHMS)
        key, _ = await self._callbacks.key_async(kid)
        return self._decode_callback(signature, _require_key(key, kid), body, aud, issuer)

    def verify_command_exit(
        self,
        *,
        body: Union[bytes, str],
        signature: str,
        aud: AudienceMatcher,
        issuer: Optional[str] = None,
    ) -> SandboxCommandExitEvent:
        """Verify a signed command-exit webhook request and return its payload."""
        if not aud:
            raise ValueError("aud is required")
        kid = self._kid(signature, _CALLBACK_ALGORITHMS)
        key, _ = self._callbacks.key_sync(kid)
        return self._decode_command_exit(signature, _require_key(key, kid), body, aud, issuer)

    async def averify_command_exit(
        self,
        *,
        body: Union[bytes, str],
        signature: str,
        aud: AudienceMatcher,
        issuer: Optional[str] = None,
    ) -> SandboxCommandExitEvent:
        """Async version of :meth:`verify_command_exit`."""
        if not aud:
            raise ValueError("aud is required")
        kid = self._kid(signature, _CALLBACK_ALGORITHMS)
        key, _ = await self._callbacks.key_async(kid)
        return self._decode_command_exit(signature, _require_key(key, kid), body, aud, issuer)

    def _kid(self, token: str, algorithms: list[str]) -> str:
        if not token:
            raise SandboxTokenVerificationError("token is empty")
        try:
            header = self._jwt.get_unverified_header(token)
        except self._jwt.PyJWTError as e:
            raise SandboxTokenVerificationError(f"malformed token: {e}") from e
        if header.get("alg") not in algorithms:
            raise SandboxTokenVerificationError(f"unexpected signing algorithm: {header.get('alg')!r}")
        kid = header.get("kid")
        if not isinstance(kid, str) or not kid:
            raise SandboxTokenVerificationError("token has no kid")
        return kid

    def _decode(
        self,
        token: str,
        key: Any,
        audience: Optional[str],
        issuer: Optional[str],
        required: list[str],
        algorithms: list[str],
    ) -> dict[str, Any]:
        try:
            return self._jwt.decode(
                token,
                key,
                algorithms=algorithms,
                audience=audience,
                issuer=issuer.rstrip("/") if issuer else None,
                leeway=_LEEWAY_SECONDS,
                options={"require": required, "verify_aud": audience is not None},
            )
        except self._jwt.PyJWTError as e:
            raise SandboxTokenVerificationError(f"invalid token: {e}") from e

    def _decode_user_token(self, token: str, key: Any, audience: str, issuer: Optional[str]) -> SandboxUser:
        claims = self._decode(
            token,
            key,
            _service_host(audience),
            issuer,
            ["exp", "iat", "iss", "aud", "sub"],
            _USER_TOKEN_ALGORITHMS,
        )
        subject = claims["sub"]
        if not isinstance(subject, str) or not subject or subject in (_CALLBACK_SUBJECT, _COMMAND_EXIT_SUBJECT):
            raise SandboxTokenVerificationError("token is not a user token")
        return SandboxUser(
            subject=subject,
            email=claims.get("email") or None,
            name=claims.get("name") or None,
            expires_at=datetime.fromtimestamp(claims["exp"], tz=timezone.utc),
        )

    def _verify_signed_body(
        self,
        signature: str,
        key: Any,
        body: Union[bytes, str],
        subject: str,
        wrong_subject_msg: str,
        aud: Optional[AudienceMatcher],
        issuer: Optional[str],
    ) -> bytes:
        claims = self._decode(
            signature,
            key,
            aud if isinstance(aud, str) else None,
            issuer,
            ["exp", "iat", "iss", "aud", "sub", "body_sha256"],
            _CALLBACK_ALGORITHMS,
        )
        if callable(aud):
            audiences = [claims["aud"]] if isinstance(claims["aud"], str) else claims["aud"]
            if not any(isinstance(a, str) and aud(a) for a in audiences):
                raise SandboxTokenVerificationError("signature audience does not match")
        if claims["sub"] != subject:
            raise SandboxTokenVerificationError(wrong_subject_msg)
        raw = body.encode() if isinstance(body, str) else body
        expected = claims["body_sha256"]
        if not isinstance(expected, str) or not hmac.compare_digest(expected, hashlib.sha256(raw).hexdigest()):
            raise SandboxTokenVerificationError("body does not match signature")
        return raw

    def _decode_callback(
        self,
        signature: str,
        key: Any,
        body: Union[bytes, str],
        aud: Optional[AudienceMatcher],
        issuer: Optional[str],
    ) -> SandboxCallback:
        raw = self._verify_signed_body(
            signature, key, body, _CALLBACK_SUBJECT, "signature is not a callback signature", aud, issuer
        )
        return _parse_callback(raw)

    def _decode_command_exit(
        self,
        signature: str,
        key: Any,
        body: Union[bytes, str],
        aud: Optional[AudienceMatcher],
        issuer: Optional[str],
    ) -> SandboxCommandExitEvent:
        raw = self._verify_signed_body(
            signature, key, body, _COMMAND_EXIT_SUBJECT, "signature is not a command-exit signature", aud, issuer
        )
        return _parse_command_exit(raw)


class _JWKSCache:
    """Caches one JWKS by kid.

    With a fallback URL, an HTTP 401, 403 or 404 from the URL reads the
    fallback instead: a LangSmith version that does not serve the URL yet.
    Those versions answer 401, because the path falls into their authenticated
    sandbox routes.
    """

    def __init__(
        self,
        jwt: Any,
        url: str,
        timeout: float,
        lock: threading.Lock,
        *,
        fallback_url: Optional[str] = None,
    ) -> None:
        self._jwt = jwt
        self._url = url
        self._fallback_url = fallback_url
        self._timeout = timeout
        self._lock = lock
        self._fetch_lock = threading.Lock()
        self._afetch_lock: Optional[asyncio.Lock] = None
        self._afetch_loop: Optional[asyncio.AbstractEventLoop] = None
        self._keys: Optional[PyJWKSet] = None
        self._from_fallback = False
        self._fetched_at = 0.0

    def _cached_key(self, kid: str, now: float) -> tuple[Any, bool, bool]:
        """Return the cached key, whether it came from the fallback, and whether to refetch."""
        with self._lock:
            keys = self._keys
            from_fallback = self._from_fallback
            fresh = now - self._fetched_at < _JWKS_TTL_SECONDS
            may_refresh = now - self._fetched_at >= _JWKS_MIN_REFRESH_SECONDS
        key = _find_key(keys, kid) if keys is not None else None
        if key is not None and fresh:
            return key, from_fallback, False
        return key, from_fallback, keys is None or not fresh or may_refresh

    def _store(self, data: Any, from_fallback: bool, now: float) -> Any:
        if not isinstance(data, dict) or not isinstance(data.get("keys"), list):
            raise SandboxTokenVerificationError("invalid JWKS: expected an object with a keys array")
        usable = [k for k in data["keys"] if isinstance(k, dict)]
        try:
            keys = self._jwt.PyJWKSet.from_dict({"keys": usable})
        except (self._jwt.PyJWTError, KeyError, TypeError, ValueError) as e:
            raise SandboxTokenVerificationError(f"invalid JWKS: {e}") from e
        with self._lock:
            self._keys = keys
            self._from_fallback = from_fallback
            self._fetched_at = now
        return keys

    def _urls(self) -> list[tuple[str, bool]]:
        urls = [(self._url, False)]
        if self._fallback_url:
            urls.append((self._fallback_url, True))
        return urls

    def _response(self, url: str, resp: Any, is_last: bool) -> Optional[Any]:
        """Return the JWKS in resp, or None to try the fallback if it is not served."""
        if resp.status_code in _NOT_SERVED_STATUSES and not is_last:
            return None
        resp.raise_for_status()
        return resp.json()

    def key_sync(self, kid: str) -> tuple[Any, bool]:
        """Return the key for kid (None if absent) and whether it came from the fallback."""
        key, from_fallback, refresh = self._cached_key(kid, time.monotonic())
        if refresh:
            # Serialized and re-checked so concurrent misses share one fetch.
            with self._fetch_lock:
                now = time.monotonic()
                key, from_fallback, refresh = self._cached_key(kid, now)
                if refresh:
                    urls = self._urls()
                    for i, (url, from_fallback) in enumerate(urls):
                        try:
                            data = self._response(url, httpx.get(url, timeout=self._timeout), i == len(urls) - 1)
                        except (httpx.HTTPError, ValueError) as e:
                            raise SandboxTokenVerificationError(f"failed to fetch JWKS from {url}: {e}") from e
                        if data is not None:
                            break
                    key = _find_key(self._store(data, from_fallback, now), kid)
        return key, from_fallback

    def _async_fetch_lock(self) -> asyncio.Lock:
        loop = asyncio.get_running_loop()
        with self._lock:
            if self._afetch_lock is None or self._afetch_loop is not loop:
                self._afetch_lock = asyncio.Lock()
                self._afetch_loop = loop
            return self._afetch_lock

    async def key_async(self, kid: str) -> tuple[Any, bool]:
        """Async version of :meth:`key_sync`."""
        key, from_fallback, refresh = self._cached_key(kid, time.monotonic())
        if refresh:
            async with self._async_fetch_lock():
                now = time.monotonic()
                key, from_fallback, refresh = self._cached_key(kid, now)
                if refresh:
                    urls = self._urls()
                    async with httpx.AsyncClient(timeout=self._timeout) as client:
                        for i, (url, from_fallback) in enumerate(urls):
                            try:
                                data = self._response(url, await client.get(url), i == len(urls) - 1)
                            except (httpx.HTTPError, ValueError) as e:
                                raise SandboxTokenVerificationError(f"failed to fetch JWKS from {url}: {e}") from e
                            if data is not None:
                                break
                    key = _find_key(self._store(data, from_fallback, now), kid)
        return key, from_fallback


def _refuse_callback_key(key: Any, from_fallback: bool) -> None:
    """Refuse a user token whose kid is a sandbox callback key.

    Keys read from the fallback are LangSmith's own JWKS, not callback keys.
    """
    if key is not None and not from_fallback:
        raise SandboxTokenVerificationError("token is signed with a sandbox callback key")


def _find_key(keys: Any, kid: str) -> Any:
    for k in keys.keys:
        if k.key_id == kid:
            return k
    return None


def _require_key(key: Any, kid: str) -> Any:
    if key is None:
        raise SandboxTokenVerificationError(f"unknown signing key: {kid}")
    return key


def _parse_callback(raw: bytes) -> SandboxCallback:
    try:
        payload = json.loads(raw)
        identity = payload["identity"]
        request = payload.get("request")
        return SandboxCallback(
            host=payload["host"],
            port=int(payload["port"]),
            identity=SandboxCallbackIdentity(
                tenant_id=identity["tenant_id"],
                sandbox_id=identity["sandbox_id"],
                organization_id=identity.get("organization_id"),
                ls_user_id=identity.get("ls_user_id"),
            ),
            request=_parse_full_request(request) if request else None,
        )
    except (ValueError, KeyError, TypeError, binascii.Error) as e:
        raise SandboxTokenVerificationError(f"malformed callback body: {e}") from e


def _parse_full_request(r: Mapping[str, Any]) -> SandboxCallbackRequest:
    return SandboxCallbackRequest(
        method=r["method"],
        url=r["url"],
        scheme=r["scheme"],
        host=r["host"],
        path=r["path"],
        query=r.get("query") or None,
        headers={k: list(v) for k, v in (r.get("headers") or {}).items()},
        body=base64.b64decode(r.get("body_base64") or "", validate=True),
        body_truncated=bool(r.get("body_truncated")),
    )


def _parse_command_exit(raw: bytes) -> SandboxCommandExitEvent:
    try:
        data = json.loads(raw)
        if not isinstance(data, Mapping):
            raise TypeError("body must be a JSON object")
        identity = data["identity"]
        if not isinstance(identity, Mapping):
            raise TypeError("identity must be a JSON object")
        event = data["event"]
        command_id = data["command_id"]
        status = data["status"]
        finished_at_raw = data["finished_at"]
        if (
            event != "command.exited"
            or not isinstance(command_id, str)
            or not command_id
            or not isinstance(status, str)
            or not status
            or not isinstance(finished_at_raw, str)
            or not isinstance(identity["tenant_id"], str)
            or not identity["tenant_id"]
            or not isinstance(identity["sandbox_id"], str)
            or not identity["sandbox_id"]
        ):
            raise ValueError("missing or invalid required fields")
        exit_code = data.get("exit_code")
        if exit_code is not None and (isinstance(exit_code, bool) or not isinstance(exit_code, int)):
            raise TypeError("exit_code must be an integer")
        metadata = data.get("metadata")
        if metadata is not None and not isinstance(metadata, Mapping):
            raise TypeError("metadata must be a JSON object")
        return SandboxCommandExitEvent(
            event=event,
            identity=SandboxCallbackIdentity(
                tenant_id=identity["tenant_id"],
                sandbox_id=identity["sandbox_id"],
                organization_id=identity.get("organization_id"),
                ls_user_id=identity.get("ls_user_id"),
            ),
            sandbox_name=data.get("sandbox_name") or None,
            command_id=command_id,
            status=status,
            exit_code=exit_code,
            reason=data.get("reason") or None,
            finished_at=datetime.fromisoformat(finished_at_raw.replace("Z", "+00:00")),
            stdout_size_bytes=int(data.get("stdout_size_bytes", 0)),
            stderr_size_bytes=int(data.get("stderr_size_bytes", 0)),
            metadata=dict(metadata) if metadata is not None else None,
        )
    except (ValueError, KeyError, TypeError) as e:
        raise SandboxTokenVerificationError(f"malformed command-exit body: {e}") from e
