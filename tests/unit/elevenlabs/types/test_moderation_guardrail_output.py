from elevenlabs.types.moderation_guardrail_output import ModerationGuardrailOutput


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
            "sexual": {"is_enabled": True, "threshold": 0},
            "violence": {"is_enabled": True, "threshold": 0},
            "violence_graphic": {"is_enabled": True, "threshold": 0},
            "harassment": {"is_enabled": True, "threshold": 0},
            "harassment_threatening": {"is_enabled": True, "threshold": 0},
            "hate": {"is_enabled": True, "threshold": 0},
            "hate_threatening": {"is_enabled": True, "threshold": 0},
            "self_harm_instructions": {"is_enabled": True, "threshold": 0},
            "self_harm": {"is_enabled": True, "threshold": 0},
            "self_harm_intent": {"is_enabled": True, "threshold": 0},
            "sexual_minors": {"is_enabled": True, "threshold": 0},
        },
    }
    instance = ModerationGuardrailOutput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
