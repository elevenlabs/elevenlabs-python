from elevenlabs.types.reception_conversation_detail import ReceptionConversationDetail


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
        "workspace_id": "test-value",
        "agent_id": "test-value",
        "channel": "phone",
        "direction": "inbound",
        "call_sid": "test-value",
        "status": "initiated",
        "start_time_unix_secs": 1,
        "call_duration_secs": 1,
        "usage": {
            "channels": [{"channel": "phone", "quantity": 1}],
            "llm_tokens": [
                {
                    "charge_type": "llm_input_tokens",
                    "model": "gpt-4o-mini",
                    "quantity": 1,
                }
            ],
            "state": "within_allowance",
        },
        "analysis": {
            "title": "test-value",
            "summary": "test-value",
            "intent": "test-value",
            "priority": "emergency",
            "is_spam": True,
        },
        "recording_available": True,
        "transcript": [
            {"role": "receptionist", "message": "test-value", "time_in_call_secs": 1}
        ],
        "messages": [
            {
                "message_id": "test-value",
                "body": "test-value",
                "from_name": "test-value",
                "from_phone": "test-value",
                "phone_verified": True,
                "label": "test-value",
                "priority": "emergency",
                "created_at_unix": 1,
            }
        ],
        "knowledge_gaps": [
            {
                "knowledge_gap_id": "test-value",
                "question": "test-value",
                "answer": "test-value",
                "status": "open",
                "created_at_unix": 1,
            }
        ],
    }
    instance = ReceptionConversationDetail.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
