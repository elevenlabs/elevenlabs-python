"""Speech Engine without ML-DSA-44 (Python 3.8, cryptography<48): HS256 still works, ML-DSA fails loudly."""

import base64
import os
import sys
import warnings

import httpx
import pytest
from .speech_engine_helpers import Running, connect_and_init
from .test_speech_engine_auth import TEST_API_KEY, _create_test_jwt, _valid_payload

from elevenlabs import AsyncElevenLabs
from elevenlabs.speech_engine import SpeechEngineServer
from elevenlabs.speech_engine import resource as resource_module
from elevenlabs.speech_engine.upstream_auth import UPSTREAM_AUTH_ENV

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
def _no_mldsa(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv(UPSTREAM_AUTH_ENV, raising=False)
    monkeypatch.delenv("ELEVENLABS_API_KEY", raising=False)
    monkeypatch.setitem(sys.modules, "cryptography.hazmat.primitives.asymmetric.mldsa", None)
    package = sys.modules.get("cryptography.hazmat.primitives.asymmetric")
    if package is not None and hasattr(package, "mldsa"):
        monkeypatch.delattr(package, "mldsa")


def _client() -> AsyncElevenLabs:
    body = {"speech_engine_id": ENGINE, "name": "t", "speech_engine": {"ws_url": "wss://x/ws"}, "upstream_auth": UPSTREAM_AUTH}
    transport = httpx.MockTransport(lambda _request: httpx.Response(200, json=body))
    return AsyncElevenLabs(api_key=TEST_API_KEY, httpx_client=httpx.AsyncClient(transport=transport))


@pytest.mark.asyncio
async def test_get_works_but_verifying_raises() -> None:
    engine = await _client().speech_engine.get(ENGINE)
    with pytest.raises(RuntimeError, match="Python 3.9"):
        engine.verify_request({"x-elevenlabs-speech-engine-signature": "a.b.c"})


@pytest.mark.asyncio
async def test_resource_serve_raises_at_once(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(resource_module, "_STARTUP_RETRY_DELAYS", (60.0,))
    engine = await _client().speech_engine.get(ENGINE)
    with pytest.raises(RuntimeError, match="Python 3.9"):
        await engine.serve(port=0)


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
