from elevenlabs.types.conversation_charging_common_model import (
    ConversationChargingCommonModel,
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
        "dev_discount": True,
        "is_burst": True,
        "tier": "test-value",
        "llm_usage": {"irreversible_generation": {}, "initiated_generation": {}},
        "llm_price": 1,
        "llm_charge": 1,
        "call_charge": 1,
        "platform_charge": 1,
        "platform_usage": {
            "category_usage": {"key": {"credits": 1, "price": 1, "quantity": 1}}
        },
        "platform_price": 1,
        "free_minutes_consumed": 1,
        "free_llm_dollars_consumed": 1,
        "tts_usage": {
            "primary_tts_model": "test-value",
            "total_audio_output_seconds": 1,
            "total_characters": 1,
            "per_voice_usage": [{"voice_id": "test-value", "audio_output_seconds": 1}],
        },
        "asr_usage": {
            "asr_model": "test-value",
            "total_transcription_calls": 1,
            "total_audio_input_seconds": 1,
        },
        "analysis": {
            "total": {
                "price": 1,
                "charge": 1,
                "runs": 1,
                "price_per_feature": {"key": 1},
                "charge_per_feature": {"key": 1},
            },
            "last_run": {
                "price": 1,
                "charge": 1,
                "price_per_feature": {"key": 1},
                "charge_per_feature": {"key": 1},
            },
        },
        "voice_surcharge_charge": 1,
    }
    instance = ConversationChargingCommonModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
