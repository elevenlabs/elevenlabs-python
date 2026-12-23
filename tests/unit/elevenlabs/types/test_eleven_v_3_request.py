from elevenlabs.types.eleven_v_3_request import ElevenV3Request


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
        "webhook": {"type": "all"},
        "text": "test-value",
        "voice": "test-value",
        "output_format": "mp3_22050_32",
        "pronunciation_dictionary_locators": [
            {"pronunciation_dictionary_id": "test-value", "version_id": "test-value"}
        ],
        "model_id": "eleven_v3",
        "language_code": "test-value",
        "voice_settings": {"stability": 0},
    }
    instance = ElevenV3Request.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
