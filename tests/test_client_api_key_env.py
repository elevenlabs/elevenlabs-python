"""ElevenLabs() / AsyncElevenLabs() read ELEVENLABS_API_KEY when the client is
created, not when ``elevenlabs.client`` is imported, so a key loaded after the
import (for example with ``load_dotenv()``, as the README quickstart does) is used.
"""

from elevenlabs.client import AsyncElevenLabs, ElevenLabs


def test_sync_client_reads_env_key_set_after_import(monkeypatch):
    monkeypatch.setenv("ELEVENLABS_API_KEY", "sk-from-env")
    client = ElevenLabs()
    assert client._client_wrapper.get_headers()["xi-api-key"] == "sk-from-env"


def test_async_client_reads_env_key_set_after_import(monkeypatch):
    monkeypatch.setenv("ELEVENLABS_API_KEY", "sk-from-env")
    client = AsyncElevenLabs()
    assert client._client_wrapper.get_headers()["xi-api-key"] == "sk-from-env"


def test_explicit_api_key_wins_over_env(monkeypatch):
    monkeypatch.setenv("ELEVENLABS_API_KEY", "sk-from-env")
    assert ElevenLabs(api_key="sk-explicit")._client_wrapper.get_headers()["xi-api-key"] == "sk-explicit"
    assert AsyncElevenLabs(api_key="sk-explicit")._client_wrapper.get_headers()["xi-api-key"] == "sk-explicit"


def test_no_key_sent_without_env(monkeypatch):
    monkeypatch.delenv("ELEVENLABS_API_KEY", raising=False)
    assert "xi-api-key" not in ElevenLabs()._client_wrapper.get_headers()
    assert "xi-api-key" not in AsyncElevenLabs()._client_wrapper.get_headers()
