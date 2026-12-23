from elevenlabs.types.language_preset_output import LanguagePresetOutput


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
        "overrides": {
            "asr": {"keywords": ["test-value"]},
            "turn": {"noisy_environment_message": "test-value"},
            "tts": {
                "voice_id": "test-value",
                "stability": 1,
                "speed": 1,
                "similarity_boost": 1,
                "clone_strength": 1,
                "gain_db": 1,
            },
            "conversation": {"text_only": True, "max_duration_seconds": 1},
            "agent": {
                "first_message": "test-value",
                "language": "test-value",
                "max_conversation_duration_message": "test-value",
            },
        },
        "first_message_translation": {
            "source_hash": "test-value",
            "text": "test-value",
        },
        "soft_timeout_translation": {"source_hash": "test-value", "text": "test-value"},
        "noisy_environment_message_translation": {
            "source_hash": "test-value",
            "text": "test-value",
        },
    }
    instance = LanguagePresetOutput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
