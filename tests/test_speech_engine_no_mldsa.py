"""Speech Engine without ML-DSA-44 (Python 3.8, cryptography<48): HS256 still works, pinned keys fail loudly."""

import asyncio
import base64
import json
import os
import sys
import typing
import warnings

import httpx
import pytest
from .speech_engine_helpers import Running, connect_and_init, expect_401
from .test_speech_engine_auth import TEST_API_KEY, _create_test_jwt, _valid_payload

from elevenlabs import AsyncElevenLabs
from elevenlabs.speech_engine import SpeechEngineServer
from elevenlabs.speech_engine import resource as resource_module
from elevenlabs.speech_engine.upstream_auth import UPSTREAM_AUTH_ENV, mldsa_available

ENGINE = "seng_123"
UPSTREAM_AUTH = {
    "issuer": "https://api.elevenlabs.io/v1/oidc/workspaces/ws_abc",
    "keys": [
        {
            "kid": "sekey_one",
            "kty": "AKP",
            "alg": "ML-DSA-44",
            "use": "sig",
            "pub": base64.urlsafe_b64encode(os.urandom(1312)).rstrip(b"=").decode(),
        }
    ],
}


@pytest.fixture(autouse=True)
def _no_mldsa(monkeypatch: pytest.MonkeyPatch) -> typing.Iterator[None]:
    monkeypatch.delenv(UPSTREAM_AUTH_ENV, raising=False)
    monkeypatch.delenv("ELEVENLABS_API_KEY", raising=False)
    monkeypatch.setitem(sys.modules, "cryptography.hazmat.primitives.asymmetric.mldsa", None)
    package = sys.modules.get("cryptography.hazmat.primitives.asymmetric")
    if package is not None and hasattr(package, "mldsa"):
        monkeypatch.delattr(package, "mldsa")
    mldsa_available.cache_clear()  # the probe is cached per process; re-probe without the module
    yield
    mldsa_available.cache_clear()


def _client() -> AsyncElevenLabs:
    body = {"speech_engine_id": ENGINE, "name": "t", "speech_engine": {"ws_url": "wss://x/ws"}, "upstream_auth": UPSTREAM_AUTH}
    transport = httpx.MockTransport(lambda _request: httpx.Response(200, json=body))
    return AsyncElevenLabs(api_key=TEST_API_KEY, httpx_client=httpx.AsyncClient(transport=transport))


LEGACY_HEADERS = {"X-ElevenLabs-Speech-Engine-Authorization": "Bearer " + _create_test_jwt(_valid_payload())}


def test_probe_reports_unavailable() -> None:
    assert not mldsa_available()


@pytest.mark.asyncio
async def test_verify_request_falls_back_to_hs256() -> None:
    engine = await _client().speech_engine.get(ENGINE)
    with pytest.warns(FutureWarning, match="Python 3.9.2"):
        assert engine.verify_request(LEGACY_HEADERS)
    with pytest.warns(FutureWarning):
        assert not engine.verify_request({"x-elevenlabs-speech-engine-signature": "a.b.c"})


@pytest.mark.asyncio
async def test_hs256_secret_is_the_request_api_key() -> None:
    engine = await _client().speech_engine.get(
        ENGINE, request_options={"additional_headers": {"xi-api-key": "engine-key"}}
    )
    header = "X-ElevenLabs-Speech-Engine-Authorization"
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FutureWarning)
        assert engine.verify_request({header: "Bearer " + _create_test_jwt(_valid_payload(), "engine-key")})
        assert not engine.verify_request(LEGACY_HEADERS)  # signed with the client's key


@pytest.mark.asyncio
async def test_resource_serve_falls_back_to_hs256(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(resource_module, "_STARTUP_RETRY_DELAYS", (60.0,))
    engine = await _client().speech_engine.get(ENGINE)
    servers = []  # type: typing.List[SpeechEngineServer]
    original = SpeechEngineServer.__init__

    def capture(self: SpeechEngineServer, **kwargs: typing.Any) -> None:
        original(self, **kwargs)
        servers.append(self)

    monkeypatch.setattr(SpeechEngineServer, "__init__", capture)
    with pytest.warns(FutureWarning, match="Python 3.9.2"):
        task = asyncio.ensure_future(engine.serve(port=0))
        for _ in range(100):
            await asyncio.sleep(0.02)
            if servers and servers[0]._server is not None:
                break
    try:
        assert (await connect_and_init(servers[0], LEGACY_HEADERS))["auth_scheme"] == "hs256"
        await expect_401(servers[0], {"X-ElevenLabs-Speech-Engine-Signature": "Bearer a.b.c"})
    finally:
        await servers[0].stop()
        await asyncio.wait_for(task, 5)


@pytest.mark.asyncio
async def test_pinned_resource_raises_on_serve(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv(UPSTREAM_AUTH_ENV, json.dumps(UPSTREAM_AUTH))
    engine = await _client().speech_engine.get(ENGINE)
    with pytest.raises(RuntimeError, match="Python 3.9"):
        await asyncio.wait_for(engine.serve(port=0), 5)
    with pytest.raises(RuntimeError, match="Python 3.9"):
        engine.verify_request(LEGACY_HEADERS)


@pytest.mark.asyncio
async def test_pinned_server_raises_on_serve() -> None:
    server = SpeechEngineServer(port=0, upstream_auth=UPSTREAM_AUTH, ws_url="wss://x/ws")
    with pytest.raises(RuntimeError, match="Python 3.9"):
        await server.serve()


@pytest.mark.asyncio
async def test_legacy_api_key_server_still_works() -> None:
    server = SpeechEngineServer(port=0, api_key=TEST_API_KEY)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FutureWarning)
        async with Running(server):
            headers = {"X-ElevenLabs-Speech-Engine-Authorization": "Bearer " + _create_test_jwt(_valid_payload())}
            ack = await connect_and_init(server, headers)
    assert ack["auth_scheme"] == "hs256"
