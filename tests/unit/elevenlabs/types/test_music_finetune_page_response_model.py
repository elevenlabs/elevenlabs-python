from elevenlabs.types.music_finetune_page_response_model import (
    MusicFinetunePageResponseModel,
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
        "finetunes": [
            {
                "id": "test-value",
                "name": "test-value",
                "tags": ["test-value"],
                "primary_genre": "test-value",
                "model_id": "test-value",
                "created_at": "test-value",
                "visibility": "private",
                "created_by": "self",
                "status": "pending",
                "training_progress": 1,
                "failure_reason": "audio_processing_failed",
            }
        ],
        "next_cursor": "test-value",
        "has_more": True,
    }
    instance = MusicFinetunePageResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
