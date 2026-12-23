from elevenlabs.types.dubbing_project_list_response import DubbingProjectListResponse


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
        "projects": [
            {
                "project_id": "test-value",
                "status": "queued",
                "reference": "test-value",
                "source_language": "test-value",
                "model_id": "test-value",
                "media": {
                    "filename": "test-value",
                    "duration_s": 1,
                    "has_video": True,
                    "mime_type": "test-value",
                },
                "language_ids": ["test-value"],
                "webhook_ids": ["test-value"],
                "revision": 1,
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
    instance = DubbingProjectListResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
