from elevenlabs.types.dubbing_language_list_response import DubbingLanguageListResponse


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
        "languages": [
            {
                "language_id": "test-value",
                "project_id": "test-value",
                "target_language": "test-value",
                "status": "queued",
                "model_id": "test-value",
                "voice_settings": {"cloning_strength": 0},
                "outputs": {"lossless_audio": "test-value", "subtitles": "test-value"},
                "revision": 1,
                "output_revision": 1,
                "error": {
                    "code": "test-value",
                    "message": "test-value",
                    "retryable": True,
                },
                "warnings": [
                    {
                        "type": "voices_not_permitted",
                        "speaker_ids": ["test-value"],
                        "message": "test-value",
                    }
                ],
                "created_at": "test-value",
                "updated_at": "test-value",
            }
        ],
        "next_cursor": "test-value",
    }
    instance = DubbingLanguageListResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
