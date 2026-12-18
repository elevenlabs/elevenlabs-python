from elevenlabs.types.get_audio_isolation_history_response_model import (
    GetAudioIsolationHistoryResponseModel,
)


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
        "items": [
            {
                "id": "test-value",
                "title": "test-value",
                "created_at_unix": 1,
                "format": "test-value",
                "duration_seconds": 1,
                "download_url": "test-value",
                "icon_url": "test-value",
                "source_video_url": "test-value",
                "supports_video": True,
                "processing": True,
                "video_processing_failed": True,
                "preview_b64": "test-value",
            }
        ],
        "has_more": True,
    }
    instance = GetAudioIsolationHistoryResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
