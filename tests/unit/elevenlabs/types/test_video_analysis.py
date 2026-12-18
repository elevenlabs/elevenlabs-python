from elevenlabs.types.video_analysis import VideoAnalysis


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
        "status": "processing",
        "data": {
            "title": "test-value",
            "description": "test-value",
            "content_type": "test-value",
            "overall_pacing": "test-value",
            "subjects": [{"name": "test-value", "description": "test-value"}],
            "segments": [
                {
                    "start_ms": 1,
                    "end_ms": 1,
                    "description": "test-value",
                    "subjects": ["test-value"],
                    "shot_type": "test-value",
                    "camera_movement": "test-value",
                    "transition_in": "test-value",
                    "has_speech": True,
                    "has_music": True,
                    "pacing": "test-value",
                }
            ],
            "key_moments": [
                {"timestamp_ms": 1, "type": "test-value", "description": "test-value"}
            ],
        },
        "updated_at_ms": 1,
    }
    instance = VideoAnalysis.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
