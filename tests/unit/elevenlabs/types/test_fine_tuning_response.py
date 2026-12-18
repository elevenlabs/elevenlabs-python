from elevenlabs.types.fine_tuning_response import FineTuningResponse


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
        "is_allowed_to_fine_tune": True,
        "state": {"key": "not_started"},
        "verification_failures": ["test-value"],
        "verification_attempts_count": 1,
        "manual_verification_requested": True,
        "language": "test-value",
        "progress": {"key": 1},
        "message": {"key": "test-value"},
        "dataset_duration_seconds": 1,
        "verification_attempts": [
            {
                "text": "test-value",
                "date_unix": 1,
                "accepted": True,
                "similarity": 1,
                "levenshtein_distance": 1,
                "recording": {
                    "recording_id": "test-value",
                    "mime_type": "test-value",
                    "size_bytes": 1,
                    "upload_date_unix": 1,
                    "transcription": "test-value",
                },
            }
        ],
        "slice_ids": ["test-value"],
        "manual_verification": {
            "extra_text": "test-value",
            "request_time_unix": 1,
            "files": [
                {
                    "file_id": "test-value",
                    "file_name": "test-value",
                    "mime_type": "test-value",
                    "size_bytes": 1,
                    "upload_date_unix": 1,
                }
            ],
        },
        "max_verification_attempts": 1,
        "next_max_verification_attempts_reset_unix_ms": 1,
        "finetuning_state": {},
    }
    instance = FineTuningResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
