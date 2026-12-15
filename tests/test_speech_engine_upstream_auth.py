"""Tests for ML-DSA-44 verification of Speech Engine upstream connections."""

import asyncio
import base64
import json
import time
import typing
import uuid
import warnings

import httpx
import pytest
from .speech_engine_helpers import Running
from .speech_engine_helpers import connect_and_init as _connect
from .speech_engine_helpers import expect_401 as _expect_401
from .test_speech_engine_auth import TEST_API_KEY, _create_test_jwt, _valid_payload

from elevenlabs import AsyncElevenLabs, ElevenLabs
from elevenlabs.core.api_error import ApiError
from elevenlabs.speech_engine import (
    SpeechEngineResource,
    SpeechEngineServer,
    SpeechEngineSession,
    UpstreamAuth,
    verify_speech_engine_signature,
)
from elevenlabs.speech_engine import resource as resource_module
from elevenlabs.speech_engine.upstream_auth import UPSTREAM_AUTH_ENV, WS_URL_ENV

# cryptography>=48 needs Python 3.9+; test_speech_engine_no_mldsa.py covers the rest.
mldsa = pytest.importorskip("cryptography.hazmat.primitives.asymmetric.mldsa")

WORKSPACE = "ws_abc"
OTHER_WORKSPACE = "ws_other"
ISSUER = f"https://api.elevenlabs.io/v1/oidc/workspaces/{WORKSPACE}"
ENGINE = "seng_123"
WS_URL = "wss://engine.example.com/ws"
KID = "sekey_one"


def _b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


class Key:
    def __init__(self, kid: str = KID) -> None:
        self.kid = kid
        self.private = mldsa.MLDSA44PrivateKey.generate()

    def jwk(self) -> typing.Dict[str, str]:
        return {"kid": self.kid, "kty": "AKP", "alg": "ML-DSA-44", "use": "sig", "pub": _b64(self.private.public_key().public_bytes_raw())}

    def sign(self, claims: typing.Dict[str, typing.Any], header: typing.Optional[typing.Dict[str, typing.Any]] = None) -> str:
        """Mint a JWT the way xi's sign_mldsa44_jwt does."""
        h = header if header is not None else {"alg": "ML-DSA-44", "typ": "JWT", "kid": self.kid}
        signing_input = _b64(json.dumps(h, separators=(",", ":")).encode()) + "." + _b64(json.dumps(claims, separators=(",", ":")).encode())
        return signing_input + "." + _b64(self.private.sign(signing_input.encode("ascii")))


def claims(**overrides: typing.Any) -> typing.Dict[str, typing.Any]:
    now = int(time.time())
    base = {
        "iss": ISSUER,
        "sub": ENGINE,
        "aud": WS_URL,
        "jti": str(uuid.uuid4()),
        "agent_id": "agent_123",
        "speech_engine_id": ENGINE,
        "conversation_id": "conv_1",
        "workspace_id": WORKSPACE,
        "iat": now,
        "exp": now + 600,
    }
    base.update(overrides)
    return {k: v for k, v in base.items() if v is not None}


def upstream_auth(*keys: Key, issuer: typing.Optional[str] = ISSUER) -> typing.Dict[str, typing.Any]:
    return {"issuer": issuer, "keys": [k.jwk() for k in keys]}


@pytest.fixture(autouse=True)
def _clean_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv(UPSTREAM_AUTH_ENV, raising=False)
    monkeypatch.delenv(WS_URL_ENV, raising=False)
    monkeypatch.delenv("ELEVENLABS_API_KEY", raising=False)


KEY = Key()


def verify(token: str, auth: typing.Any = None, **kwargs: typing.Any) -> typing.Dict[str, typing.Any]:
    kwargs.setdefault("speech_engine_id", ENGINE)
    kwargs.setdefault("ws_url", WS_URL)
    return verify_speech_engine_signature(token, auth or upstream_auth(KEY), **kwargs)


# ---------------------------------------------------------------------------
# verify_speech_engine_signature
# ---------------------------------------------------------------------------


class TestVerifySignature:
    def test_valid_token(self) -> None:
        assert verify("Bearer " + KEY.sign(claims()))["conversation_id"] == "conv_1"

    def test_accepts_without_bearer_prefix(self) -> None:
        verify(KEY.sign(claims()))

    def test_accepts_audience_list(self) -> None:
        verify(KEY.sign(claims(aud=["other", WS_URL])))

    def test_accepts_second_key_in_set(self) -> None:
        second = Key("sekey_two")
        verify(second.sign(claims()), upstream_auth(KEY, second))

    # Factories, not dicts: claims() reads the clock, so build them when the test runs, not at collection.
    @pytest.mark.parametrize(
        "make_claims,message",
        [
            (lambda: claims(iss="https://api.elevenlabs.io/v1/oidc/workspaces/ws_other"), "issuer"),
            (lambda: claims(iss="https://api.elevenlabs.io/convai/speech-engine"), "issuer"),
            (lambda: claims(workspace_id=OTHER_WORKSPACE), "workspace"),
            (lambda: claims(sub="seng_other", speech_engine_id="seng_other"), "speech engine"),
            (lambda: claims(sub="seng_other"), "sub and speech_engine_id"),
            (lambda: claims(aud="wss://attacker.example.com/ws"), "audience"),
            (lambda: claims(aud=None), "audience"),
            (lambda: claims(exp=int(time.time()) - 120), "expired"),
            (lambda: claims(iat=int(time.time()) + 120), "future"),
            (lambda: claims(nbf=int(time.time()) + 120), "not yet valid"),
            (lambda: claims(exp=None), "exp"),
            (lambda: claims(iat=None), "iat"),
            (lambda: claims(exp=True), "exp"),
            (lambda: claims(exp=float("nan")), "exp"),
            (lambda: claims(exp=float("inf")), "exp"),
            (lambda: claims(nbf=float("nan")), "not yet valid"),
        ],
    )
    def test_rejects_claims(self, make_claims: typing.Callable[[], typing.Dict[str, typing.Any]], message: str) -> None:
        with pytest.raises(ValueError, match=message):
            verify(KEY.sign(make_claims()))

    def test_accepts_clock_skew_within_leeway(self) -> None:
        now = int(time.time())
        verify(KEY.sign(claims(exp=now - 50, iat=now - 650)))
        verify(KEY.sign(claims(iat=now + 50, exp=now + 650)))

    def test_engine_check_is_optional(self) -> None:
        token = KEY.sign(claims(sub="seng_x", speech_engine_id="seng_x"))
        verify_speech_engine_signature(token, upstream_auth(KEY), ws_url=WS_URL)

    def test_ws_url_is_required(self) -> None:
        for ws_url in ["", None]:
            with pytest.raises(ValueError, match="ws_url is required"):
                verify_speech_engine_signature(KEY.sign(claims()), upstream_auth(KEY), ws_url=ws_url)  # type: ignore[arg-type]

    def test_rejects_key_outside_set(self) -> None:
        with pytest.raises(ValueError, match="signature mismatch"):
            verify(Key(KID).sign(claims()))

    @pytest.mark.parametrize(
        "header,message",
        [
            ({"alg": "HS256", "typ": "JWT", "kid": KID}, "alg"),
            ({"alg": "none", "kid": KID}, "alg"),
            ({"alg": "ML-DSA-44", "typ": "JWT"}, "kid"),
            ({"alg": "ML-DSA-44", "kid": "sekey_unknown"}, "kid"),
            ({"alg": "ML-DSA-44", "kid": KID, "crit": ["exp"]}, "crit"),
        ],
    )
    def test_rejects_header(self, header: typing.Dict[str, typing.Any], message: str) -> None:
        with pytest.raises(ValueError, match=message):
            verify(KEY.sign(claims(), header))

    def test_rejects_legacy_hs256_token(self) -> None:
        with pytest.raises(ValueError, match="alg"):
            verify(_create_test_jwt(_valid_payload()))

    def test_rejects_tampered_payload(self) -> None:
        header, _, signature = KEY.sign(claims()).split(".")
        forged = _b64(json.dumps(claims(workspace_id=WORKSPACE, conversation_id="conv_evil")).encode())
        with pytest.raises(ValueError, match="signature mismatch"):
            verify(f"{header}.{forged}.{signature}")

    def test_rejects_padded_or_non_canonical_base64(self) -> None:
        header, payload, signature = KEY.sign(claims()).split(".")
        with pytest.raises(ValueError, match="base64url"):
            verify(f"{header}.{payload}.{signature}=")
        with pytest.raises(ValueError, match="base64url"):
            verify(f"{header}.{payload}.{signature[:-1]}+")

    def test_rejects_truncated_signature(self) -> None:
        header, payload, signature = KEY.sign(claims()).split(".")
        with pytest.raises(ValueError, match="signature length"):
            verify(f"{header}.{payload}.{signature[:-8]}")

    def test_rejects_malformed(self) -> None:
        for token in ["", "a.b", "not.a.jwt", "Bearer "]:
            with pytest.raises(ValueError):
                verify(token)


# ---------------------------------------------------------------------------
# UpstreamAuth.parse
# ---------------------------------------------------------------------------


class TestParse:
    def test_parses_json_and_workspace(self) -> None:
        auth = UpstreamAuth.parse(json.dumps(upstream_auth(KEY)))
        assert auth is not None
        assert auth.workspace_id == WORKSPACE
        assert list(auth.keys) == [KID]

    def test_empty_keys_or_issuer_are_unusable(self) -> None:
        assert UpstreamAuth.parse({"issuer": None, "keys": []}) is None
        assert UpstreamAuth.parse(upstream_auth()) is None
        assert UpstreamAuth.parse(upstream_auth(KEY, issuer=None)) is None

    def test_skips_other_algorithms(self) -> None:
        other = dict(KEY.jwk(), kid="k2", alg="ML-DSA-65")
        auth = UpstreamAuth.parse({"issuer": ISSUER, "keys": [other, KEY.jwk()]})
        assert auth is not None and list(auth.keys) == [KID]

    def test_use_unset_or_null_means_sig(self) -> None:
        unset = {k: v for k, v in KEY.jwk().items() if k != "use"}
        null = dict(KEY.jwk(), kid="k2", use=None)
        enc = dict(KEY.jwk(), kid="k3", use="enc")
        auth = UpstreamAuth.parse({"issuer": ISSUER, "keys": [unset, null, enc]})
        assert auth is not None and sorted(auth.keys) == sorted([KID, "k2"])

    @pytest.mark.parametrize(
        "value",
        [
            "not json",
            [],
            {"issuer": "https://api.elevenlabs.io/convai/speech-engine", "keys": []},
            {"issuer": ISSUER + "/", "keys": []},
            {"issuer": ISSUER, "keys": [dict(KEY.jwk(), pub="AAAA")]},
            {"issuer": ISSUER, "keys": [dict(KEY.jwk(), pub="not base64!")]},
            {"issuer": ISSUER, "keys": "nope"},
        ],
    )
    def test_rejects_malformed(self, value: typing.Any) -> None:
        with pytest.raises(ValueError):
            UpstreamAuth.parse(value)


# ---------------------------------------------------------------------------
# SpeechEngineServer over a real socket
# ---------------------------------------------------------------------------


SIG = "X-ElevenLabs-Speech-Engine-Signature"
LEGACY = "X-ElevenLabs-Speech-Engine-Authorization"


class TestServerPinned:
    @pytest.mark.asyncio
    async def test_accepts_signature_and_sends_init_ack(self) -> None:
        server = SpeechEngineServer(port=0, upstream_auth=upstream_auth(KEY), speech_engine_id=ENGINE, ws_url=WS_URL)
        async with Running(server):
            ack = await _connect(server, {SIG: "Bearer " + KEY.sign(claims())})
        assert ack["type"] == "init_ack"
        assert ack["auth_scheme"] == "ml-dsa-44"
        assert ack["sdk_name"] == "elevenlabs-python"
        assert isinstance(ack["sdk_version"], str) and ack["sdk_version"]

    @pytest.mark.asyncio
    async def test_env_var_pins_keys(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv(UPSTREAM_AUTH_ENV, json.dumps(upstream_auth(KEY)))
        monkeypatch.setenv(WS_URL_ENV, WS_URL)
        server = SpeechEngineServer(port=0)
        async with Running(server):
            await _expect_401(server, {SIG: "Bearer " + KEY.sign(claims(aud="wss://other/ws"))})
            assert (await _connect(server, {SIG: "Bearer " + KEY.sign(claims())}))["auth_scheme"] == "ml-dsa-44"
            await _expect_401(server, {SIG: "Bearer " + Key().sign(claims())})

    @pytest.mark.asyncio
    async def test_argument_wins_over_env(self, monkeypatch: pytest.MonkeyPatch) -> None:
        other = Key("sekey_env")
        monkeypatch.setenv(UPSTREAM_AUTH_ENV, json.dumps(upstream_auth(other)))
        server = SpeechEngineServer(port=0, upstream_auth=upstream_auth(KEY), ws_url=WS_URL)
        async with Running(server):
            await _connect(server, {SIG: "Bearer " + KEY.sign(claims())})
            await _expect_401(server, {SIG: "Bearer " + other.sign(claims())})

    @pytest.mark.asyncio
    async def test_ignores_legacy_header_even_with_api_key(self) -> None:
        server = SpeechEngineServer(port=0, upstream_auth=upstream_auth(KEY), ws_url=WS_URL, api_key=TEST_API_KEY)
        async with Running(server):
            await _expect_401(server, {LEGACY: "Bearer " + _create_test_jwt(_valid_payload())})

    @pytest.mark.asyncio
    async def test_rejects_wrong_engine_and_audience(self) -> None:
        server = SpeechEngineServer(port=0, upstream_auth=upstream_auth(KEY), speech_engine_id=ENGINE, ws_url=WS_URL)
        async with Running(server):
            await _expect_401(server, {SIG: KEY.sign(claims(sub="seng_x", speech_engine_id="seng_x"))})
            await _expect_401(server, {SIG: KEY.sign(claims(aud="wss://other/ws"))})
            await _expect_401(server, {})

    @pytest.mark.asyncio
    async def test_unrelated_repeated_header_does_not_break_verification(self) -> None:
        server = SpeechEngineServer(port=0, upstream_auth=upstream_auth(KEY), ws_url=WS_URL)
        async with Running(server):
            await _connect(server, [(SIG, KEY.sign(claims())), ("X-Extra", "a"), ("X-Extra", "b")])
            await _expect_401(server, [("X-Extra", "a"), ("X-Extra", "b")])

    @pytest.mark.asyncio
    async def test_rejects_repeated_signature_header(self) -> None:
        server = SpeechEngineServer(port=0, upstream_auth=upstream_auth(KEY), ws_url=WS_URL)
        async with Running(server):
            good = "Bearer " + KEY.sign(claims())
            await _expect_401(server, [(SIG, good), (SIG, good)])

    @pytest.mark.asyncio
    async def test_requires_ws_url(self, monkeypatch: pytest.MonkeyPatch) -> None:
        with pytest.raises(RuntimeError, match=WS_URL_ENV):
            await asyncio.wait_for(SpeechEngineServer(port=0, upstream_auth=upstream_auth(KEY), speech_engine_id=ENGINE).serve(), 5)
        monkeypatch.setenv(UPSTREAM_AUTH_ENV, json.dumps(upstream_auth(KEY)))
        with pytest.raises(RuntimeError, match=WS_URL_ENV):
            await asyncio.wait_for(SpeechEngineServer(port=0).serve(), 5)

    @pytest.mark.asyncio
    async def test_ws_url_argument_wins_over_env(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv(WS_URL_ENV, "wss://env/ws")
        server = SpeechEngineServer(port=0, upstream_auth=upstream_auth(KEY), ws_url=WS_URL)
        async with Running(server):
            await _connect(server, {SIG: KEY.sign(claims())})
            await _expect_401(server, {SIG: KEY.sign(claims(aud="wss://env/ws"))})

    def test_rejects_unusable_upstream_auth(self) -> None:
        with pytest.raises(ValueError, match="no issuer or no ML-DSA-44 key"):
            SpeechEngineServer(upstream_auth=upstream_auth())


class TestServerLegacyAndDisabled:
    @pytest.mark.asyncio
    async def test_api_key_only_warns_and_uses_hs256(self) -> None:
        server = SpeechEngineServer(port=0, api_key=TEST_API_KEY)
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            async with Running(server):
                ack = await _connect(server, {LEGACY: "Bearer " + _create_test_jwt(_valid_payload())})
        assert ack["auth_scheme"] == "hs256"
        assert any(issubclass(w.category, FutureWarning) and UPSTREAM_AUTH_ENV in str(w.message) for w in caught)

    @pytest.mark.asyncio
    async def test_disable_auth_reports_none(self) -> None:
        server = SpeechEngineServer(port=0, disable_auth=True)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            async with Running(server):
                assert (await _connect(server, {}))["auth_scheme"] == "none"

    @pytest.mark.asyncio
    async def test_no_keys_and_no_api_key_raises(self) -> None:
        with pytest.raises(RuntimeError, match="disable_auth=True"):
            await SpeechEngineServer(port=0).serve()


# ---------------------------------------------------------------------------
# SpeechEngineResource with a mocked API
# ---------------------------------------------------------------------------


def _engine_json(auth: typing.Dict[str, typing.Any], ws_url: str = WS_URL) -> typing.Dict[str, typing.Any]:
    return {"speech_engine_id": ENGINE, "name": "test", "speech_engine": {"ws_url": ws_url}, "upstream_auth": auth}


class FakeApi:
    """Serves GET /v1/speech-engine/{id} from a queue of bodies; the last one repeats."""

    def __init__(self, *bodies: typing.Any, lookup_id: str = ENGINE) -> None:
        self.bodies = list(bodies)
        self.calls = 0
        self.lookup_id = lookup_id

    def handler(self, request: httpx.Request) -> httpx.Response:
        assert request.url.path == f"/v1/speech-engine/{self.lookup_id}"
        self.calls += 1
        body = self.bodies.pop(0) if len(self.bodies) > 1 else self.bodies[0]
        if isinstance(body, int):
            return httpx.Response(body, json={"detail": "error"})
        return httpx.Response(200, json=body)

    def async_client(self) -> AsyncElevenLabs:
        return AsyncElevenLabs(api_key=TEST_API_KEY, httpx_client=httpx.AsyncClient(transport=httpx.MockTransport(self.handler)))

    def sync_client(self) -> ElevenLabs:
        return ElevenLabs(api_key=TEST_API_KEY, httpx_client=httpx.Client(transport=httpx.MockTransport(self.handler)))


class TestResource:
    @pytest.mark.asyncio
    async def test_verify_request_uses_response_keys(self) -> None:
        engine = await FakeApi(_engine_json(upstream_auth(KEY))).async_client().speech_engine.get(ENGINE)
        assert engine.verify_request({SIG.lower(): "Bearer " + KEY.sign(claims())})
        assert engine.verify_request({SIG: "Bearer " + KEY.sign(claims())})
        assert not engine.verify_request({SIG.lower(): KEY.sign(claims(aud="wss://other/ws"))})
        assert not engine.verify_request({SIG.lower(): KEY.sign(claims(sub="seng_x", speech_engine_id="seng_x"))})
        assert not engine.verify_request({SIG.lower(): [KEY.sign(claims()), KEY.sign(claims())]})

    @pytest.mark.asyncio
    async def test_agent_alias_lookup_checks_canonical_engine_id(self) -> None:
        alias = "agent_" + ENGINE.split("_", 1)[1]
        api = FakeApi(_engine_json(upstream_auth(KEY)), _engine_json(upstream_auth(KEY)), lookup_id=alias)
        engine = await api.async_client().speech_engine.get(alias)
        assert engine.engine_id == alias
        assert engine.verify_request({SIG.lower(): KEY.sign(claims())})
        assert not engine.verify_request({SIG.lower(): KEY.sign(claims(sub="seng_x", speech_engine_id="seng_x"))})
        await engine.refresh_upstream_auth()  # refresh looks up by the alias, still checks the seng_ ID
        assert engine.verify_request({SIG.lower(): KEY.sign(claims())})

    @pytest.mark.asyncio
    @pytest.mark.parametrize("use_async", [True, False])
    async def test_refresh_reuses_request_api_key(self, use_async: bool) -> None:
        sent: typing.List[typing.Optional[str]] = []
        api = FakeApi(_engine_json(upstream_auth(KEY)))
        handler = api.handler

        def recording(request: httpx.Request) -> httpx.Response:
            sent.append(request.headers.get("xi-api-key"))
            return handler(request)

        api.handler = recording  # type: ignore[method-assign]
        options: typing.Any = {"additional_headers": {"xi-api-key": "engine-key"}}
        if use_async:
            engine = await api.async_client().speech_engine.get(ENGINE, request_options=options)
        else:
            engine = api.sync_client().speech_engine.get(ENGINE, request_options=options)
        await engine.refresh_upstream_auth()
        assert sent == ["engine-key", "engine-key"]

    @pytest.mark.asyncio
    async def test_verify_request_rejects_header_in_two_casings(self) -> None:
        engine = await FakeApi(_engine_json(upstream_auth(KEY))).async_client().speech_engine.get(ENGINE)
        good = KEY.sign(claims())
        assert not engine.verify_request({SIG.lower(): good, SIG: good})
        assert not engine.verify_request({SIG: good, SIG.upper(): good})

    @pytest.mark.asyncio
    async def test_verify_request_rejects_repeated_keys_in_multi_mappings(self) -> None:
        from websockets.datastructures import Headers

        engine = await FakeApi(_engine_json(upstream_auth(KEY))).async_client().speech_engine.get(ENGINE)
        good = KEY.sign(claims())
        assert not engine.verify_request(Headers([(SIG, good), (SIG.lower(), good)]))
        assert engine.verify_request(Headers([(SIG, good), ("Accept", "a"), ("Accept", "b")]))
        assert not engine.verify_request(Headers([("Accept", "a"), ("Accept", "b")]))

    @pytest.mark.asyncio
    async def test_verify_request_never_accepts_legacy_header(self) -> None:
        engine = await FakeApi(_engine_json(upstream_auth(KEY))).async_client().speech_engine.get(ENGINE)
        assert not engine.verify_request({LEGACY.lower(): "Bearer " + _create_test_jwt(_valid_payload())})

    @pytest.mark.asyncio
    async def test_empty_keys_reject_everything(self) -> None:
        engine = await FakeApi(_engine_json({"issuer": None, "keys": []})).async_client().speech_engine.get(ENGINE)
        assert not engine.verify_request({SIG.lower(): KEY.sign(claims())})
        assert not engine.verify_request({LEGACY.lower(): _create_test_jwt(_valid_payload())})

    @pytest.mark.asyncio
    async def test_pinned_keys_win_over_response(self, monkeypatch: pytest.MonkeyPatch) -> None:
        pinned = Key("sekey_pinned")
        monkeypatch.setenv(UPSTREAM_AUTH_ENV, json.dumps(upstream_auth(pinned)))
        engine = await FakeApi(_engine_json(upstream_auth(KEY))).async_client().speech_engine.get(ENGINE)
        assert engine.verify_request({SIG.lower(): pinned.sign(claims())})
        assert not engine.verify_request({SIG.lower(): KEY.sign(claims())})

    @pytest.mark.asyncio
    async def test_pinned_resource_without_response_needs_ws_url(self, monkeypatch: pytest.MonkeyPatch) -> None:
        engine = SpeechEngineResource(ENGINE, upstream_auth=upstream_auth(KEY))
        assert not engine.verify_request({SIG.lower(): KEY.sign(claims())})
        with pytest.raises(RuntimeError, match=WS_URL_ENV):
            await asyncio.wait_for(engine.serve(port=0), 5)
        monkeypatch.setenv(WS_URL_ENV, WS_URL)
        assert engine.verify_request({SIG.lower(): KEY.sign(claims())})
        assert not engine.verify_request({SIG.lower(): KEY.sign(claims(aud="wss://other/ws"))})

    @pytest.mark.asyncio
    async def test_response_ws_url_wins_over_env(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv(WS_URL_ENV, "wss://env/ws")
        engine = await FakeApi(_engine_json(upstream_auth(KEY))).async_client().speech_engine.get(ENGINE)
        assert engine.verify_request({SIG.lower(): KEY.sign(claims())})
        assert not engine.verify_request({SIG.lower(): KEY.sign(claims(aud="wss://env/ws"))})

    @pytest.mark.asyncio
    async def test_refresh_rotates_and_keeps_keys_on_empty_or_error(self) -> None:
        rotated = Key("sekey_rotated")
        api = FakeApi(_engine_json(upstream_auth(KEY)), _engine_json(upstream_auth(rotated)), _engine_json(upstream_auth()), 500)
        engine = await api.async_client().speech_engine.get(ENGINE)
        await engine.refresh_upstream_auth()
        assert engine.verify_request({SIG.lower(): rotated.sign(claims())})
        assert not engine.verify_request({SIG.lower(): KEY.sign(claims())})
        await engine.refresh_upstream_auth()  # empty keys: keep the rotated ones
        assert engine.verify_request({SIG.lower(): rotated.sign(claims())})
        with pytest.raises(Exception):
            await engine.refresh_upstream_auth()  # HTTP 500
        assert engine.verify_request({SIG.lower(): rotated.sign(claims())})

    @pytest.mark.asyncio
    async def test_refresh_with_sync_client(self) -> None:
        rotated = Key("sekey_rotated")
        api = FakeApi(_engine_json(upstream_auth(KEY)), _engine_json(upstream_auth(rotated)))
        engine = api.sync_client().speech_engine.get(ENGINE)
        await engine.refresh_upstream_auth()
        assert engine.verify_request({SIG.lower(): rotated.sign(claims())})

    @pytest.mark.asyncio
    async def test_refresh_picks_up_new_ws_url(self) -> None:
        api = FakeApi(_engine_json(upstream_auth(KEY)), _engine_json(upstream_auth(KEY), ws_url="wss://new/ws"))
        engine = await api.async_client().speech_engine.get(ENGINE)
        await engine.refresh_upstream_auth()
        assert engine.verify_request({SIG.lower(): KEY.sign(claims(aud="wss://new/ws"))})
        assert not engine.verify_request({SIG.lower(): KEY.sign(claims())})

    @pytest.mark.asyncio
    async def test_serve_retries_empty_keys_then_accepts(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr(resource_module, "_STARTUP_RETRY_DELAYS", (0.01, 0.01, 0.01))
        empty = _engine_json({"issuer": None, "keys": []})
        api = FakeApi(empty, empty, 500, _engine_json(upstream_auth(KEY)))
        engine = await api.async_client().speech_engine.get(ENGINE)
        server_box = {}  # type: typing.Dict[str, typing.Any]
        original = SpeechEngineServer.__init__

        def capture(self: SpeechEngineServer, **kwargs: typing.Any) -> None:
            original(self, **kwargs)
            server_box["server"] = self

        monkeypatch.setattr(SpeechEngineServer, "__init__", capture)
        task = asyncio.ensure_future(engine.serve(port=0))
        for _ in range(100):
            await asyncio.sleep(0.02)
            if "server" in server_box and server_box["server"]._server is not None:
                break
        server = server_box["server"]
        try:
            assert api.calls == 4
            assert (await _connect(server, {SIG: "Bearer " + KEY.sign(claims())}))["auth_scheme"] == "ml-dsa-44"
            await _expect_401(server, {LEGACY: _create_test_jwt(_valid_payload())})
        finally:
            await server.stop()
            await task

    @pytest.mark.asyncio
    @pytest.mark.parametrize("cancel_serve", [False, True])
    async def test_serve_waits_for_refresher_cleanup(self, monkeypatch: pytest.MonkeyPatch, cancel_serve: bool) -> None:
        cleaned = []  # type: typing.List[bool]

        async def refresh_forever(self: SpeechEngineResource) -> None:
            try:
                await asyncio.sleep(3600)
            finally:
                await asyncio.sleep(0.05)
                cleaned.append(True)

        monkeypatch.setattr(SpeechEngineResource, "_refresh_periodically", refresh_forever)
        engine = await FakeApi(_engine_json(upstream_auth(KEY))).async_client().speech_engine.get(ENGINE)
        server_box = {}  # type: typing.Dict[str, typing.Any]
        original = SpeechEngineServer.__init__

        def capture(self: SpeechEngineServer, **kwargs: typing.Any) -> None:
            original(self, **kwargs)
            server_box["server"] = self

        monkeypatch.setattr(SpeechEngineServer, "__init__", capture)
        task = asyncio.ensure_future(engine.serve(port=0))
        for _ in range(100):
            await asyncio.sleep(0.02)
            if "server" in server_box and server_box["server"]._server is not None:
                break
        if cancel_serve:
            task.cancel()
            with pytest.raises(asyncio.CancelledError):
                await asyncio.wait_for(task, 5)
        else:
            await server_box["server"].stop()
            await asyncio.wait_for(task, 5)
        assert cleaned == [True]

    @pytest.mark.asyncio
    async def test_serve_fails_when_keys_never_arrive(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr(resource_module, "_STARTUP_RETRY_DELAYS", (0.01, 0.01))
        api = FakeApi(_engine_json({"issuer": None, "keys": []}))
        engine = await api.async_client().speech_engine.get(ENGINE)
        with pytest.raises(RuntimeError, match="disable_auth=True"):
            await engine.serve(port=0)
        assert api.calls == 1 + 3

    @pytest.mark.asyncio
    async def test_serve_does_not_retry_client_errors(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr(resource_module, "_STARTUP_RETRY_DELAYS", (0.01, 0.01))
        api = FakeApi(_engine_json({"issuer": None, "keys": []}), 401)
        engine = await api.async_client().speech_engine.get(ENGINE)
        with pytest.raises(ApiError) as exc:
            await engine.serve(port=0)
        assert exc.value.status_code == 401
        assert api.calls == 1 + 1

    @pytest.mark.asyncio
    async def test_serve_chains_last_transient_error(self, monkeypatch: pytest.MonkeyPatch) -> None:
        from elevenlabs.core import http_client

        monkeypatch.setattr(resource_module, "_STARTUP_RETRY_DELAYS", (0.01, 0.01))
        monkeypatch.setattr(http_client, "_retry_timeout", lambda *_, **__: 0)
        api = FakeApi(_engine_json({"issuer": None, "keys": []}), 503)
        engine = await api.async_client().speech_engine.get(ENGINE)
        with pytest.raises(RuntimeError, match="disable_auth=True") as exc:
            await engine.serve(port=0)
        assert isinstance(exc.value.__cause__, ApiError) and exc.value.__cause__.status_code == 503
        assert api.calls == 1 + 3 * 3  # the HTTP client also retries a 5xx twice per attempt

    @pytest.mark.asyncio
    async def test_serve_disable_auth_skips_keys(self) -> None:
        api = FakeApi(_engine_json({"issuer": None, "keys": []}))
        engine = await api.async_client().speech_engine.get(ENGINE)
        task = asyncio.ensure_future(engine.serve(port=0, disable_auth=True))
        await asyncio.sleep(0.1)
        assert not task.done()
        task.cancel()
        with pytest.raises(asyncio.CancelledError):
            await task
        assert api.calls == 1


# ---------------------------------------------------------------------------
# Session init_ack
# ---------------------------------------------------------------------------


class _Ws:
    def __init__(self) -> None:
        self.sent = []  # type: typing.List[typing.Dict[str, typing.Any]]

    async def send(self, data: str) -> None:
        self.sent.append(json.loads(data))

    async def recv(self) -> str:
        raise ConnectionError

    async def close(self) -> None:
        pass


class TestInitAck:
    @pytest.mark.asyncio
    async def test_sent_before_on_init(self) -> None:
        ws = _Ws()
        session = SpeechEngineSession(ws, auth_scheme="ml-dsa-44")
        seen = []  # type: typing.List[int]
        session.on("init", lambda _cid: seen.append(len(ws.sent)))
        await session._handle_message({"type": "init", "conversation_id": "conv_1"})
        assert ws.sent[0]["type"] == "init_ack" and seen == [1]

    @pytest.mark.asyncio
    async def test_not_sent_without_auth_scheme(self) -> None:
        ws = _Ws()
        await SpeechEngineSession(ws)._handle_message({"type": "init", "conversation_id": "conv_1"})
        assert ws.sent == []

    def test_rejects_unknown_scheme(self) -> None:
        with pytest.raises(ValueError):
            SpeechEngineSession(_Ws(), auth_scheme="rsa")

    def test_resource_create_session_passes_scheme(self) -> None:
        session = SpeechEngineResource(ENGINE).create_session(_Ws(), auth_scheme="ml-dsa-44")
        assert session._auth_scheme == "ml-dsa-44"
