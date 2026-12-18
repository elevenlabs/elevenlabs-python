from elevenlabs.types.model import Model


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
        "model_id": "test-value",
        "name": "test-value",
        "can_be_finetuned": True,
        "can_do_text_to_speech": True,
        "can_do_voice_conversion": True,
        "can_use_style": True,
        "can_use_speaker_boost": True,
        "serves_pro_voices": True,
        "token_cost_factor": 1,
        "description": "test-value",
        "requires_alpha_access": True,
        "max_characters_request_free_user": 1,
        "max_characters_request_subscribed_user": 1,
        "maximum_text_length_per_request": 1,
        "languages": [{"language_id": "test-value", "name": "test-value"}],
        "model_rates": {"character_cost_multiplier": 1, "cost_discount_multiplier": 1},
        "concurrency_group": "test-value",
    }
    instance = Model.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
