from elevenlabs.types.get_conversation_summary_response_model import (
    GetConversationSummaryResponseModel,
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
        "conversation_id": "test-value",
        "agent_id": "test-value",
        "status": "initiated",
        "call_summary_title": "test-value",
        "transcript_summary": "test-value",
        "call_successful": "success",
        "message_count": 1,
        "messages": [{"role": "user", "message": "test-value"}],
        "messages_omitted": True,
        "note": "test-value",
    }
    instance = GetConversationSummaryResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
