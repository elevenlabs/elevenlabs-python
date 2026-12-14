"""SpeechEngineServer — standalone WebSocket server for Speech Engine."""

import asyncio
import http
import os
import typing
import warnings

from .session import SpeechEngineSession, _make_log, _wire_handlers
from .types import WebSocketLike
from .upstream_auth import (
    AUTH_SCHEME_HS256,
    AUTH_SCHEME_MLDSA,
    AUTH_SCHEME_NONE,
    LEGACY_HEADER,
    SIGNATURE_HEADER,
    UPSTREAM_AUTH_ENV,
    WS_URL_ENV,
    header_value,
    mldsa_available,
    pinned_upstream_auth,
    verify_speech_engine_signature,
)


class SpeechEngineServer:
    """Standalone WebSocket server that produces :class:`SpeechEngineSession`
    instances for each incoming connection from the ElevenLabs Speech Engine
    API.

    Every incoming connection must carry an ``X-ElevenLabs-Speech-Engine-Signature``
    ML-DSA-44 JWT that verifies against ``upstream_auth`` (as returned by
    ``client.speech_engine.get(...)``) or ``ELEVENLABS_SPEECH_ENGINE_UPSTREAM_AUTH``,
    with the engine's ``ws_url`` as its audience.
    Prefer ``SpeechEngineResource.serve``, which fetches and refreshes the keys.
    With only an API key, the deprecated HS256 header is checked instead.

    Example::

        server = SpeechEngineServer(
            port=3001,
            upstream_auth=engine.config.upstream_auth,
            ws_url=engine.config.speech_engine.ws_url,
            speech_engine_id=engine.config.speech_engine_id,
            debug=True,
            on_transcript=handle_transcript,
        )
        await server.serve()
    """

    def __init__(
        self,
        *,
        port: int = 3001,
        path: typing.Optional[str] = None,
        api_key: typing.Optional[str] = None,
        debug: bool = False,
        disable_auth: bool = False,
        upstream_auth: typing.Any = None,
        speech_engine_id: typing.Optional[str] = None,
        ws_url: typing.Optional[str] = None,
        _verify: typing.Optional[typing.Callable[[typing.Any], typing.Any]] = None,
        **handlers: typing.Any,
    ) -> None:
        """Initialize a Speech Engine server.

        :param upstream_auth: The engine's ``upstream_auth`` (issuer and keys) to pin.
        :param speech_engine_id: If set, accept only tokens for this engine.
        :param ws_url: The engine's ``speech_engine.ws_url``; tokens must carry it as their audience.
            Required with pinned keys (or set ``ELEVENLABS_SPEECH_ENGINE_WS_URL``).
        :param api_key: Deprecated: verifies the HS256 header when no keys are configured.
        :param disable_auth: If ``True``, skip verification of incoming
            connections (on-prem deployments, which send no signature).
            **Insecure** on the internet — only enable this if the server is
            protected by an IP allowlist scoped to ElevenLabs' egress
            ranges. Without one, anyone on the internet can open a session
            and consume your compute and downstream LLM quota.
        """
        self._port = port
        self._path = path
        self._api_key = api_key
        self._debug = debug
        self._disable_auth = disable_auth
        self._upstream_auth = pinned_upstream_auth(upstream_auth) if upstream_auth is not None else None
        self._speech_engine_id = speech_engine_id
        self._ws_url = ws_url
        self._verify = _verify
        self._auth_scheme = None  # type: typing.Optional[str]
        self._handlers = handlers
        self._stop_event = None  # type: typing.Optional[asyncio.Event]
        self._server = None  # type: typing.Any
        self._log = _make_log(debug)

    def handle_connection(self, ws: WebSocketLike) -> SpeechEngineSession:
        """Wrap *ws* in a :class:`SpeechEngineSession` with the server's
        handlers wired up.

        Use this when you manage your own WebSocket server and want to wrap
        individual connections.  The returned session's :meth:`run` must
        still be awaited by the caller.
        """
        self._log("creating new session")
        session = SpeechEngineSession(ws, debug=self._debug, auth_scheme=self._auth_scheme)
        _wire_handlers(session, self._handlers)
        return session

    async def serve(self) -> None:
        """Start the WebSocket server.  Blocks until :meth:`stop` is called."""
        # Use the new asyncio API explicitly: `websockets.serve` was still
        # the legacy server on websockets 13.x and only became the asyncio
        # one in 14.0. The process_request callback below relies on the
        # asyncio signature (connection, request) and connection.respond().
        from websockets.asyncio.server import serve as _ws_serve  # noqa: E402

        verify = self._resolve_auth()
        self._stop_event = asyncio.Event()

        def _process_request(
            connection: typing.Any, request: typing.Any
        ) -> typing.Any:
            if self._path is not None and request.path != self._path:
                self._log(
                    "rejected connection — path mismatch: "
                    "expected %s, got %s",
                    self._path,
                    request.path,
                )
                return connection.respond(
                    http.HTTPStatus.NOT_FOUND, "not found\n"
                )
            if verify is None:
                return None
            try:
                verify(request.headers)
            except ValueError as e:
                self._log("rejected connection — %s", e)
                return connection.respond(
                    http.HTTPStatus.UNAUTHORIZED,
                    "authorization failed\n",
                )
            return None

        async def _handler(websocket: typing.Any) -> None:
            self._log("verified connection, accepting WebSocket")
            session = self.handle_connection(websocket)
            await session.run()

        self._server = await _ws_serve(
            _handler,
            "",
            self._port,
            process_request=_process_request,
        )
        self._log("speech engine server listening on port %d", self._port)
        try:
            await self._stop_event.wait()
        finally:
            self._server.close()
            await self._server.wait_closed()

    def _resolve_auth(self) -> typing.Optional[typing.Callable[[typing.Any], typing.Any]]:
        """Pick the verifier: disabled, then a resource's, pinned keys (argument, env), then the legacy API key."""
        if self._disable_auth:
            self._auth_scheme = AUTH_SCHEME_NONE
            warnings.warn(
                "SpeechEngineServer: authentication is disabled — incoming "
                "connections will NOT be verified. Make sure the server is "
                "protected by either IP allowlist restricting traffic to "
                "ElevenLabs or custom header values.",
                UserWarning,
                stacklevel=3,
            )
            return None
        # _verify is a private hook, SpeechEngineResource.serve() can plug in its own refreshing check.
        if self._verify is not None:
            self._auth_scheme = AUTH_SCHEME_MLDSA
            return self._verify
        auth = self._upstream_auth or pinned_upstream_auth(None)
        if auth is not None:
            auth.require_keys()
            ws_url = self._ws_url or os.environ.get(WS_URL_ENV)
            if not ws_url:
                raise RuntimeError(
                    f"SpeechEngineServer with pinned upstream_auth keys needs the engine's WebSocket URL: pass "
                    f"ws_url= or set {WS_URL_ENV} to its speech_engine.ws_url, exactly as configured."
                )
            self._auth_scheme = AUTH_SCHEME_MLDSA
            engine_id = self._speech_engine_id

            def _verify_signature(headers: typing.Any) -> None:
                value = header_value(headers, SIGNATURE_HEADER)
                if not value:
                    raise ValueError("missing X-ElevenLabs-Speech-Engine-Signature header")
                verify_speech_engine_signature(value, auth, speech_engine_id=engine_id, ws_url=ws_url)

            return _verify_signature

        from .resource import verify_speech_engine_jwt  # noqa: E402

        api_key = self._api_key or os.environ.get("ELEVENLABS_API_KEY")
        if not api_key:
            raise RuntimeError(
                "SpeechEngineServer needs the engine's upstream_auth keys to verify incoming "
                "connections. Use `engine.serve()` on the engine from client.speech_engine.get(...), "
                f"or pass upstream_auth= / set {UPSTREAM_AUTH_ENV}. To run without "
                "authentication (on-prem), pass disable_auth=True — but only behind an IP allowlist."
            )
        if mldsa_available():
            advice = (
                "Use `engine.serve()` on the engine from client.speech_engine.get(...), or pass "
                f"upstream_auth= and ws_url= or set {UPSTREAM_AUTH_ENV} and {WS_URL_ENV}."
            )
        else:
            advice = "Upgrade to Python 3.9.2+ with cryptography>=48 to verify the ML-DSA-44 signature instead."
        warnings.warn(
            f"SpeechEngineServer is verifying the deprecated HS256 header signed with your API key. {advice}",
            FutureWarning,
            stacklevel=3,
        )
        self._auth_scheme = AUTH_SCHEME_HS256

        def _verify_legacy(headers: typing.Any) -> None:
            value = header_value(headers, LEGACY_HEADER)
            if not value:
                raise ValueError("missing X-Elevenlabs-Speech-Engine-Authorization header")
            verify_speech_engine_jwt(value, api_key)

        return _verify_legacy

    async def stop(self) -> None:
        """Signal the server to shut down gracefully."""
        if self._stop_event is not None:
            self._stop_event.set()
