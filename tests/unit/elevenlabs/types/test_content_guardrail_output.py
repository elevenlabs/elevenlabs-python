from elevenlabs.types.content_guardrail_output import ContentGuardrailOutput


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
        "execution_mode": "streaming",
        "config": {
            "sexual": {"is_enabled": True},
            "violence": {"is_enabled": True},
            "harassment": {"is_enabled": True},
            "self_harm": {"is_enabled": True},
            "profanity": {"is_enabled": True},
            "religion_or_politics": {"is_enabled": True},
            "medical_and_legal_information": {"is_enabled": True},
        },
        "trigger_action": {"type": "end_call"},
    }
    instance = ContentGuardrailOutput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
