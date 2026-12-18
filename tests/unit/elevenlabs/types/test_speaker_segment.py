from elevenlabs.types.speaker_segment import SpeakerSegment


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
        "id": "test-value",
        "start_time": 1,
        "end_time": 1,
        "text": "test-value",
        "subtitles": [{"start_time": 1, "end_time": 1, "lines": ["test-value"]}],
        "dubs": {
            "key": {
                "start_time": 1,
                "end_time": 1,
                "text": "test-value",
                "subtitles": [
                    {"start_time": 1, "end_time": 1, "lines": ["test-value"]}
                ],
                "audio_stale": True,
                "media_ref": {
                    "src": "test-value",
                    "content_type": "test-value",
                    "bucket_name": "test-value",
                    "random_path_slug": "test-value",
                    "duration_secs": 1,
                    "is_audio": True,
                    "url": "test-value",
                },
            }
        },
    }
    instance = SpeakerSegment.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
