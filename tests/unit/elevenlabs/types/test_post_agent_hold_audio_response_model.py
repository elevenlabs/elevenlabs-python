from elevenlabs.types.post_agent_hold_audio_response_model import (
    PostAgentHoldAudioResponseModel,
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
        "agent_id": "test-value",
        "hold_audio": {
            "audio_path": "test-value",
            "audio_url": "test-value",
            "original_filename": "test-value",
            "duration_secs": 1,
            "size_bytes": 1,
        },
    }
    instance = PostAgentHoldAudioResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
