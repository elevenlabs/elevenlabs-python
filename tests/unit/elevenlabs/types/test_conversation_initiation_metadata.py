from elevenlabs.types.conversation_initiation_metadata import (
    ConversationInitiationMetadata,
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
        "conversation_initiation_metadata_event": {
            "conversation_id": "test-value",
            "agent_output_audio_format": "pcm_8000",
            "user_input_audio_format": "pcm_8000",
        },
        "type": "conversation_initiation_metadata",
    }
    instance = ConversationInitiationMetadata.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
