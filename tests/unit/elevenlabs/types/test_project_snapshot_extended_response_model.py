from elevenlabs.types.project_snapshot_extended_response_model import (
    ProjectSnapshotExtendedResponseModel,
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
        "project_snapshot_id": "test-value",
        "project_id": "test-value",
        "created_at_unix": 1,
        "name": "test-value",
        "audio_upload": {"key": {}},
        "zip_upload": {"key": {}},
        "character_alignments": [
            {
                "characters": ["test-value"],
                "character_start_times_seconds": [1],
                "character_end_times_seconds": [1],
            }
        ],
        "audio_duration_secs": 1,
    }
    instance = ProjectSnapshotExtendedResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
