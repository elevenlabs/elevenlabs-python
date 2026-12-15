"""SpeechEngineResource — client-facing handle for a speech engine instance."""

import asyncio
import base64
import functools
import hashlib
import hmac
import json
import logging
import os
import re
import time
import typing
import warnings

from .server import SpeechEngineServer
from .session import SpeechEngineSession
from .types import WebSocketLike
from .upstream_auth import (
    AUTH_SCHEME_MLDSA,
    LEGACY_HEADER,
    SIGNATURE_HEADER,
    WS_URL_ENV,
    UpstreamAuth,
    header_value,
    mldsa_available,
    pinned_upstream_auth,
    verify_speech_engine_signature,
)
from ..core.request_options import RequestOptions
from ..types.speech_engine_response import SpeechEngineResponse

logger = logging.getLogger("elevenlabs.speech_engine")

_ISSUER = "https://api.elevenlabs.io/convai/speech-engine"
_SUBJECT = "convai_speech_engine_upstream"
_LEEWAY_SECONDS = 60
_RESIDENCY_KEY_SUFFIX = re.compile(r"_residency_[a-z0-9]+$")
# Timer only, no refresh on an unknown kid: the API announces a new key in upstream_auth while still signing
# with the old one, and the user rotates when they choose. A refresh on unknown kid would let anyone trigger API calls.
_REFRESH_INTERVAL_SECONDS = 3600.0
_STARTUP_RETRY_DELAYS = (1.0, 2.0, 4.0, 8.0, 15.0)


def _normalize_api_key_for_signing(api_key: str) -> str:
    """Trim the key and drop any ``_residency_<region>`` suffix.

    The API signs Speech Engine JWTs with the SHA-256 of the *base* key, so a
    data-residency key such as ``sk_..._residency_in`` must have its suffix
    removed before it is hashed here.
    """
    return _RESIDENCY_KEY_SUFFIX.sub("", api_key.strip())


def _base64url_decode(data: str) -> bytes:
    padded = data.replace("-", "+").replace("_", "/")
    remainder = len(padded) % 4
    if remainder:
        padded += "=" * (4 - remainder)
    return base64.b64decode(padded)


def verify_speech_engine_jwt(value: str, api_key: str) -> typing.Dict[str, typing.Any]:
    """Verify an HS256 JWT from the ElevenLabs Speech Engine API.

    The HMAC secret is the SHA-256 hash of the API key.  Returns the
    decoded payload on success, raises :class:`ValueError` on failure.
    """
    token = value.strip()
    if token.lower().startswith("bearer "):
        token = token[7:].strip()

    parts = token.split(".")
    if len(parts) != 3:
        raise ValueError("Invalid JWT: expected 3 parts")

    header_b64, payload_b64, signature_b64 = parts

    try:
        payload = json.loads(_base64url_decode(payload_b64))
    except Exception:
        raise ValueError("Invalid JWT: failed to decode payload")

    secret = hashlib.sha256(_normalize_api_key_for_signing(api_key).encode("utf-8")).digest()

    expected_sig = hmac.new(
        secret, f"{header_b64}.{payload_b64}".encode(), hashlib.sha256
    ).digest()
    actual_sig = _base64url_decode(signature_b64)

    if not hmac.compare_digest(expected_sig, actual_sig):
        raise ValueError(
            "Invalid JWT: signature mismatch — make sure the API key used "
            "by your Speech Engine server matches the one used to create "
            "the engine."
        )

    if payload.get("iss") != _ISSUER:
        raise ValueError(
            f'Invalid JWT: expected issuer "{_ISSUER}", got "{payload.get("iss")}"'
        )
    if payload.get("sub") != _SUBJECT:
        raise ValueError(
            f'Invalid JWT: expected subject "{_SUBJECT}", got "{payload.get("sub")}"'
        )

    now = int(time.time())

    exp = payload.get("exp")
    if not isinstance(exp, (int, float)):
        raise ValueError("Invalid JWT: missing exp claim")
    iat = payload.get("iat")
    if not isinstance(iat, (int, float)):
        raise ValueError("Invalid JWT: missing iat claim")
    if exp + _LEEWAY_SECONDS < now:
        raise ValueError("Invalid JWT: token has expired")
    if iat - _LEEWAY_SECONDS > now:
        raise ValueError("Invalid JWT: iat is in the future")

    return payload


class SpeechEngineResource:
    """Represents a speech engine instance.

    Returned by ``await client.speech_engine.get("seng_123")``.

    Use :meth:`serve` to start a standalone WebSocket server, or
    :meth:`create_session` to wrap an existing WebSocket for custom
    server integration (FastAPI, Starlette, etc.).

    Incoming connections are verified with the ML-DSA-44 keys in the engine's
    ``upstream_auth``, which :meth:`serve` refreshes hourly. To pin keys
    instead, pass ``upstream_auth=`` or set ``ELEVENLABS_SPEECH_ENGINE_UPSTREAM_AUTH``.

    Example::

        engine = await elevenlabs.speech_engine.get("seng_123")

        async def on_transcript(transcript, session):
            stream = await openai.responses.create(...)
            await session.send_response(stream)

        await engine.serve(
            port=3001,
            debug=True,
            on_transcript=on_transcript,
        )
    """

    def __init__(
        self,
        engine_id: str,
        client_wrapper: typing.Any = None,
        response: typing.Optional[SpeechEngineResponse] = None,
        *,
        upstream_auth: typing.Any = None,
        api_key: typing.Optional[str] = None,
    ) -> None:
        self.engine_id = engine_id
        self._client_wrapper = client_wrapper
        # The xi-api-key override the engine was fetched with; refreshes and the HS256 check use it.
        self._api_key = api_key

        # Full API response, accessible as engine.config.asr, engine.config.overrides, etc.
        # None when the resource is constructed directly without an API call.
        self.config: typing.Optional[SpeechEngineResponse] = response

        self._pinned = pinned_upstream_auth(upstream_auth)
        self._fetched = self._parse_response_auth(response)
        # Decided once: explicitly pinned keys never fall back; elsewhere Python 3.8 keeps the pre-ML-DSA HS256 check.
        self._hs256_fallback = self._pinned is None and not mldsa_available()

    def _get_api_key(self) -> typing.Optional[str]:
        if self._api_key:
            return self._api_key
        if self._client_wrapper is None:
            return None
        headers = self._client_wrapper.get_headers()
        return headers.get("xi-api-key")

    def _uses_signature(self) -> bool:
        if self._pinned is not None:
            return True
        if self._hs256_fallback:
            return False
        return self.config is not None or self._client_wrapper is not None

    def _canonical_engine_id(self) -> str:
        """The ``seng_`` ID tokens carry; ``engine_id`` may be the ``agent_`` alias it was looked up by."""
        canonical = getattr(self.config, "speech_engine_id", None)
        return canonical if isinstance(canonical, str) and canonical else self.engine_id

    def _ws_url(self) -> typing.Optional[str]:
        engine = getattr(self.config, "speech_engine", None)
        url = getattr(engine, "ws_url", None)
        if isinstance(url, str) and url:
            return url
        return os.environ.get(WS_URL_ENV) or None

    def _parse_response_auth(self, response: typing.Any) -> typing.Optional[UpstreamAuth]:
        if response is None:
            return None
        try:
            return UpstreamAuth.parse(getattr(response, "upstream_auth", None) or {})
        except ValueError as e:
            logger.warning("speech engine %s: ignoring unusable upstream_auth: %s", self.engine_id, e)
            return None

    def _verify_headers(self, headers: typing.Any) -> str:
        """Verify the upgrade request's headers; return the auth scheme or raise ValueError."""
        auth = self._pinned or self._fetched
        if auth is None:
            raise ValueError("no upstream_auth keys loaded; call refresh_upstream_auth()")
        auth.require_keys()  # RuntimeError, whatever the request, where ML-DSA-44 is unavailable
        value = header_value(headers, SIGNATURE_HEADER)
        if not value:
            raise ValueError("missing X-ElevenLabs-Speech-Engine-Signature header")
        ws_url = self._ws_url()
        if ws_url is None:
            raise ValueError(f"no ws_url to check the token's audience against; set {WS_URL_ENV}")
        verify_speech_engine_signature(value, auth, ws_url=ws_url, speech_engine_id=self._canonical_engine_id())
        return AUTH_SCHEME_MLDSA

    def verify_request(
        self, headers: typing.Mapping[str, typing.Any]
    ) -> bool:
        """Verify that an incoming request is from the ElevenLabs API.

        Checks the ``X-ElevenLabs-Speech-Engine-Signature`` ML-DSA-44 JWT
        against the engine's ``upstream_auth`` keys, issuer, engine ID and
        ``ws_url``. Where ML-DSA-44 is unavailable (Python 3.8) and no keys are
        pinned, checks the deprecated HS256 header with the client's API key instead.

        Only needed when managing the WebSocket upgrade yourself; then also
        call :meth:`refresh_upstream_auth` periodically to pick up rotated keys.
        When using :meth:`serve`, verification is handled automatically.

        :raises RuntimeError: keys are pinned but ML-DSA-44 is unavailable here; a setup error, not a bad request.
        """
        try:
            if self._uses_signature():
                self._verify_headers(headers)
            else:
                self._verify_legacy_headers(headers)
            return True
        except ValueError as e:
            logger.warning("speech engine %s: rejected connection: %s", self.engine_id, e)
            return False

    def _verify_legacy_headers(self, headers: typing.Any) -> None:
        if self._hs256_fallback:
            warnings.warn(
                "SpeechEngineResource.verify_request is checking the deprecated HS256 header signed with your API key. "
                "Upgrade to Python 3.9.2+ with cryptography>=48 to verify the ML-DSA-44 signature instead.",
                FutureWarning,
                stacklevel=4,
            )
        api_key = self._get_api_key()
        if not api_key:
            raise ValueError("no API key to verify the HS256 header with")
        value = header_value(headers, LEGACY_HEADER)
        if not value:
            raise ValueError("missing X-ElevenLabs-Speech-Engine-Authorization header")
        verify_speech_engine_jwt(value, api_key)

    async def refresh_upstream_auth(self) -> None:
        """Re-fetch the engine and its ``upstream_auth``; keeps the current keys if the new ones are unusable."""
        if self._client_wrapper is None:
            raise RuntimeError("this SpeechEngineResource has no client to fetch upstream_auth with")
        from ..core.client_wrapper import AsyncClientWrapper
        from .raw_client import AsyncRawSpeechEngineClient, RawSpeechEngineClient

        options: typing.Optional[RequestOptions] = (
            {"additional_headers": {"xi-api-key": self._api_key}} if self._api_key else None
        )
        if isinstance(self._client_wrapper, AsyncClientWrapper):
            raw_async = AsyncRawSpeechEngineClient(client_wrapper=self._client_wrapper)
            response = (await raw_async.get(self.engine_id, request_options=options)).data
        else:
            raw = RawSpeechEngineClient(client_wrapper=self._client_wrapper)
            loop = asyncio.get_running_loop()
            fetch = functools.partial(raw.get, self.engine_id, request_options=options)
            response = (await loop.run_in_executor(None, fetch)).data
        self.config = response
        fetched = self._parse_response_auth(response)
        if fetched is not None:
            self._fetched = fetched
        elif self._fetched is not None:
            logger.warning("speech engine %s: refresh returned no upstream_auth keys; keeping the current ones", self.engine_id)

    async def _load_keys_at_startup(self) -> None:
        if self._pinned is not None or self._fetched is not None:
            return
        from ..core.api_error import ApiError

        delays = _STARTUP_RETRY_DELAYS if self._client_wrapper is not None else ()
        last_error = None  # type: typing.Optional[Exception]
        for delay in delays + (None,):
            try:
                await self.refresh_upstream_auth()
            except ApiError as e:
                if e.status_code is not None and 400 <= e.status_code < 500 and e.status_code not in (408, 409, 429):
                    raise  # bad API key, unknown engine: retrying won't help
                last_error = e
                logger.warning("speech engine %s: fetching upstream_auth failed: %s", self.engine_id, e)
            except Exception as e:
                last_error = e
                logger.warning("speech engine %s: fetching upstream_auth failed: %s", self.engine_id, e)
            else:
                last_error = None
            if self._fetched is not None or delay is None:
                break
            await asyncio.sleep(delay)
        if self._fetched is None:
            raise RuntimeError(
                f"speech engine {self.engine_id} has no upstream_auth signing keys, so incoming connections "
                "cannot be verified. Try again later. On-prem deployments, which send no signature, "
                "must pass disable_auth=True and restrict access with an IP allowlist."
            ) from last_error

    async def _refresh_periodically(self) -> None:
        while True:
            await asyncio.sleep(_REFRESH_INTERVAL_SECONDS)
            try:
                await self.refresh_upstream_auth()
            except Exception as e:
                logger.warning("speech engine %s: refreshing upstream_auth failed: %s", self.engine_id, e)

    async def serve(
        self,
        *,
        port: int = 3001,
        path: typing.Optional[str] = None,
        debug: bool = False,
        disable_auth: bool = False,
        **handlers: typing.Any,
    ) -> None:
        """Start a standalone WebSocket server.  Blocks until stopped.

        :param disable_auth: If ``True``, skip verification of incoming
            connections (on-prem deployments, which send no signature).
            **Insecure** on the internet — only enable this if the server is
            protected by an IP allowlist scoped to ElevenLabs' egress
            ranges. Without one, anyone on the internet can open a session
            and consume your compute and downstream LLM quota.
        """
        if disable_auth or not self._uses_signature():
            server = SpeechEngineServer(
                port=port,
                path=path,
                debug=debug,
                api_key=self._get_api_key(),
                disable_auth=disable_auth,
                **handlers,
            )
            await server.serve()
            return

        await self._load_keys_at_startup()
        typing.cast(UpstreamAuth, self._pinned or self._fetched).require_keys()
        if self._ws_url() is None:
            raise RuntimeError(
                f"speech engine {self.engine_id}: no ws_url to check the token's audience against; "
                f"get the engine from the API or set {WS_URL_ENV}"
            )
        server = SpeechEngineServer(
            port=port,
            path=path,
            debug=debug,
            _verify=self._verify_headers,
            **handlers,
        )
        refresher = None  # type: typing.Optional[asyncio.Task]  # type: ignore[type-arg]
        if self._pinned is None and self._client_wrapper is not None:
            refresher = asyncio.ensure_future(self._refresh_periodically())
        try:
            await server.serve()
        finally:
            if refresher is not None:
                refresher.cancel()
                # Let an in-flight refresh unwind; a cancellation of serve() itself still propagates.
                await asyncio.gather(refresher, return_exceptions=True)

    def create_session(
        self,
        ws: WebSocketLike,
        *,
        debug: bool = False,
        auth_scheme: typing.Optional[str] = None,
    ) -> SpeechEngineSession:
        """Wrap *ws* in a :class:`SpeechEngineSession`.

        Use this for custom server integration (e.g. FastAPI, Starlette).
        Wire handlers via :meth:`~SpeechEngineSession.on` then ``await
        session.run()``. Pass the ``auth_scheme`` you verified the upgrade
        with (``"ml-dsa-44"`` after :meth:`verify_request`) to report it to ElevenLabs.
        """
        return SpeechEngineSession(ws, debug=debug, auth_scheme=auth_scheme)
