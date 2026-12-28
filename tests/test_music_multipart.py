import json

import pytest

from elevenlabs.music_custom import MusicClient, _extract_audio, _find_audio_start

SAMPLE_JSON = {"compositionPlan": {"sections": []}, "songMetadata": {"title": "Test"}}
SAMPLE_AUDIO = bytes(range(256)) * 4


def _build_multipart(line_ending: bytes) -> bytes:
    """Build a realistic multipart response with the given line ending."""
    boundary = b"--boundary123"
    nl = line_ending

    parts = []
    parts.append(boundary + nl)
    parts.append(b"Content-Type: application/json" + nl)
    parts.append(nl)
    parts.append(json.dumps(SAMPLE_JSON).encode("utf-8") + nl)
    parts.append(boundary + nl)
    parts.append(b"Content-Type: audio/mpeg" + nl)
    parts.append(b'Content-Disposition: attachment; filename="test_song.mp3"' + nl)
    parts.append(nl)
    parts.append(SAMPLE_AUDIO)
    parts.append(nl + boundary + b"--" + nl)

    return b"".join(parts)


class TestFindAudioStart:
    def test_crlf(self):
        data = b"Header: value\r\n\r\naudio data here"
        assert _find_audio_start(data, 0) == data.index(b"audio")

    def test_lf(self):
        data = b"Header: value\n\naudio data here"
        assert _find_audio_start(data, 0) == data.index(b"audio")

    def test_crlf_preferred_over_lf(self):
        data = b"Header: value\r\n\r\naudio data here"
        pos = _find_audio_start(data, 0)
        assert data[pos : pos + 5] == b"audio"

    def test_raises_when_no_separator(self):
        with pytest.raises(ValueError, match="header/body separator"):
            _find_audio_start(b"no blank line here", 0)

    def test_start_offset_respected(self):
        data = b"skip\n\nHeader: value\r\n\r\naudio"
        pos = _find_audio_start(data, 6)
        assert data[pos : pos + 5] == b"audio"


class TestParseMultipart:
    @staticmethod
    def _parse(data: bytes):
        return MusicClient._parse_multipart(None, iter([data]))  # type: ignore[arg-type]

    def test_crlf_line_endings(self):
        data = _build_multipart(b"\r\n")
        result = self._parse(data)
        assert result.audio.startswith(SAMPLE_AUDIO)
        assert result.json == SAMPLE_JSON
        assert result.filename == "test_song.mp3"

    def test_lf_line_endings(self):
        data = _build_multipart(b"\n")
        result = self._parse(data)
        assert result.audio.startswith(SAMPLE_AUDIO)
        assert result.json == SAMPLE_JSON
        assert result.filename == "test_song.mp3"

    def test_audio_bytes_not_corrupted(self):
        for nl in [b"\r\n", b"\n"]:
            data = _build_multipart(nl)
            result = self._parse(data)
            assert result.audio[:4] == SAMPLE_AUDIO[:4], (
                f"First 4 bytes mismatch with {nl!r} line endings — possible byte offset error"
            )
            assert result.audio[: len(SAMPLE_AUDIO)] == SAMPLE_AUDIO

    def test_audio_excludes_closing_boundary(self):
        for nl in [b"\r\n", b"\n"]:
            data = _build_multipart(nl)
            result = self._parse(data)
            assert result.audio == SAMPLE_AUDIO, (
                f"Trailing multipart bytes leaked into audio with {nl!r}"
            )


class TestComposeDetailedForwardsEnableLogging:
    class _RawClient:
        def __init__(self):
            self.kwargs = None

        def compose_detailed(self, **kwargs):
            self.kwargs = kwargs
            raw = self

            class _Response:
                data = iter([_build_multipart(b"\r\n")])
                headers = {}

                def __enter__(self):
                    return self

                def __exit__(self, *exc):
                    return False

            return _Response()

    def _client(self):
        client = MusicClient.__new__(MusicClient)
        client._raw_client = self._RawClient()  # type: ignore[attr-defined]
        return client

    def test_forwarded(self):
        client = self._client()
        client.compose_detailed(prompt="x", enable_logging=False)
        assert client._raw_client.kwargs["enable_logging"] is False  # type: ignore[attr-defined]


class TestExtractAudio:
    def test_lf_body_keeps_trailing_cr_byte(self):
        data = b"Header: value\n\naudio\r\n--b--\n"
        start = data.index(b"audio")
        assert _extract_audio(data, start, b"--b") == b"audio\r"

    def test_crlf_body_strips_crlf(self):
        data = b"Header: value\r\n\r\naudio\r\n--b--\r\n"
        start = data.index(b"audio")
        assert _extract_audio(data, start, b"--b") == b"audio"
