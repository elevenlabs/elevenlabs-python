from elevenlabs.types.input_audio_chunk import InputAudioChunk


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
        "message_type": "test-value",
        "audio_base_64": "test-value",
        "commit": True,
        "previous_text": "test-value",
        "keyterm_library": ["test-value"],
    }
    instance = InputAudioChunk.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
