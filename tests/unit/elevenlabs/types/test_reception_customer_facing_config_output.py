from elevenlabs.types.reception_customer_facing_config_output import (
    ReceptionCustomerFacingConfigOutput,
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
        "additional_instructions": "test-value",
        "tone_traits": ["test-value"],
        "details_to_collect": ["test-value"],
        "llm": "gpt-4o-mini",
        "reasoning_effort": "none",
        "disable_rag": True,
        "background_voice_detection": True,
        "turn_eagerness": "patient",
        "voice_id": "test-value",
        "language": "test-value",
        "additional_languages": ["test-value"],
        "first_message": "test-value",
        "first_message_mode": "interruptible",
        "enable_end_call_tool": True,
        "enable_skip_turn_tool": True,
        "enable_play_keypad_touch_tone_tool": True,
        "agent_rules": [
            {
                "title": "test-value",
                "description": "test-value",
                "priority": "strict",
                "id": "test-value",
                "created_at_unix": 1,
                "updated_at_unix": 1,
            }
        ],
        "transfer_rules": [
            {
                "label": "test-value",
                "phone_number": "test-value",
                "condition": "test-value",
                "post_dial_digits": "test-value",
                "id": "test-value",
                "created_at_unix": 1,
                "updated_at_unix": 1,
            }
        ],
        "hide_caller_number_on_transfers": True,
        "record_after_transfers": True,
        "procedures": [
            {
                "name": "test-value",
                "trigger": "test-value",
                "body": "test-value",
                "id": "test-value",
                "created_at_unix": 1,
                "updated_at_unix": 1,
                "source_key": "test-value",
            }
        ],
        "enable_secure_mode": True,
        "enable_spam_protection": True,
    }
    instance = ReceptionCustomerFacingConfigOutput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
