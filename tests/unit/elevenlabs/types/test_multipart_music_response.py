from elevenlabs.types.multipart_music_response import MultipartMusicResponse


def _decode_bytes(value):
    """
    Recursively decodes `bytes` back to `str`, so a binary field's round-trip compares equal to
    the wire-shaped `str` it was validated from: pydantic coerces a `str` input into `bytes` for a
    `bytes`-typed field, and `model_dump_original` returns it as `bytes`, not the original `str`.
    """
    if isinstance(value, bytes):
        return value.decode("utf-8")
    if isinstance(value, dict):
        return {key: _decode_bytes(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_decode_bytes(item) for item in value]
    return value


def test_fully_populated_round_trip():
    wire = {
        "metadata": {
            "composition_plan": {
                "positive_global_styles": ["test-value"],
                "negative_global_styles": ["test-value"],
                "sections": [
                    {
                        "section_name": "test-value",
                        "positive_local_styles": ["test-value"],
                        "negative_local_styles": ["test-value"],
                        "duration_ms": 3000,
                        "lines": ["test-value"],
                    }
                ],
            },
            "song_metadata": {
                "title": "test-value",
                "description": "test-value",
                "genres": ["test-value"],
                "languages": ["test-value"],
                "is_explicit": True,
            },
            "words_timestamps": [{"word": "test-value", "start_ms": 1, "end_ms": 1}],
            "waveform_visual": [1],
        },
        "audio": "test-value",
    }
    instance = MultipartMusicResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
