from elevenlabs.types.conversation_history_sip_trunking_phone_call_model import (
    ConversationHistorySipTrunkingPhoneCallModel,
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
        "direction": "inbound",
        "phone_number_id": "test-value",
        "agent_number": "test-value",
        "external_number": "test-value",
        "call_result": "answered",
        "type": "sip_trunking",
        "call_id": "test-value",
        "call_sid": "test-value",
        "conference_transfer_sip_call_id": "test-value",
        "sip_header_dynamic_variables": {"key": "test-value"},
    }
    instance = ConversationHistorySipTrunkingPhoneCallModel.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
