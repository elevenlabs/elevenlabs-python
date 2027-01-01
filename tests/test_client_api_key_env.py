"""ELEVENLABS_API_KEY is read when the client is built, not at import time."""

from elevenlabs.client import AsyncElevenLabs, ElevenLabs


def test_api_key_set_after_import_is_used(monkeypatch):
    monkeypatch.setenv("ELEVENLABS_API_KEY", "sk-set-after-import")
    assert (
        ElevenLabs()._client_wrapper.get_headers().get("xi-api-key")
        == "sk-set-after-import"
    )


def test_async_api_key_set_after_import_is_used(monkeypatch):
    monkeypatch.setenv("ELEVENLABS_API_KEY", "sk-set-after-import")
    assert (
        AsyncElevenLabs()._client_wrapper.get_headers().get("xi-api-key")
        == "sk-set-after-import"
    )


def test_explicit_api_key_still_wins_over_env(monkeypatch):
    monkeypatch.setenv("ELEVENLABS_API_KEY", "sk-from-env")
    client = ElevenLabs(api_key="sk-explicit")
    assert client._client_wrapper.get_headers().get("xi-api-key") == "sk-explicit"


def test_no_api_key_header_without_env(monkeypatch):
    monkeypatch.delenv("ELEVENLABS_API_KEY", raising=False)
    assert ElevenLabs()._client_wrapper.get_headers().get("xi-api-key") is None
