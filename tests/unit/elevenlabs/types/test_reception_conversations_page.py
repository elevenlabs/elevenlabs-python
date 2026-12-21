from elevenlabs.types.reception_conversations_page import ReceptionConversationsPage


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
        "conversations": [
            {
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
            }
        ],
        "next_cursor": "test-value",
        "has_more": True,
    }
    instance = ReceptionConversationsPage.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
