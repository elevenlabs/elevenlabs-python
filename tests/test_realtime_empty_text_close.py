import json

import pytest
from websockets.exceptions import ConnectionClosed
from websockets.frames import Close

import elevenlabs.realtime_tts as realtime_tts
from elevenlabs.client import ElevenLabs
from elevenlabs.core.api_error import ApiError


class FakeSocket:
    def __init__(self, close_code: int, close_reason: str = "") -> None:
        self.close_code = close_code
        self.close_reason = close_reason
        self.sent: list[dict] = []

    def send(self, payload: str) -> None:
        self.sent.append(json.loads(payload))

    def recv(self, timeout: float | None = None) -> str:
        raise ConnectionClosed(Close(self.close_code, self.close_reason), None)


class FakeConnection:
    def __init__(self, socket: FakeSocket) -> None:
        self.socket = socket

    def __enter__(self) -> FakeSocket:
        return self.socket

    def __exit__(self, *exc_info: object) -> bool:
        return False


def run(chunks: list[str], close_code: int, monkeypatch) -> list[bytes]:
    socket = FakeSocket(close_code, "generation failed" if close_code != 1000 else "")
    monkeypatch.setattr(
        realtime_tts, "connect", lambda *args, **kwargs: FakeConnection(socket)
    )
    client = ElevenLabs(api_key="local-test")
    return list(
        client.text_to_speech.convert_realtime("voice", text=iter(chunks))
    )


def test_empty_text_stream_closed_with_1000_ends_without_audio(monkeypatch) -> None:
    assert run([], 1000, monkeypatch) == []


def test_empty_text_stream_closed_with_1011_raises_api_error(monkeypatch) -> None:
    with pytest.raises(ApiError) as error:
        run([], 1011, monkeypatch)
    assert error.value.status_code == 1011
    assert error.value.body == "generation failed"


def test_text_stream_closed_with_1011_raises_api_error(monkeypatch) -> None:
    with pytest.raises(ApiError) as error:
        run(["Hello"], 1011, monkeypatch)
    assert error.value.status_code == 1011
