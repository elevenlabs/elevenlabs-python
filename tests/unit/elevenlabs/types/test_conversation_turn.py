from elevenlabs.types.conversation_turn import ConversationTurn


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
        "turn_id": "test-value",
        "status": "in_progress",
        "output": [
            {
                "type": "text",
                "role": "agent",
                "id": "test-value",
                "text": "test-value",
                "created_at_unix_ms": 1,
            }
        ],
        "error": {"type": "test-value", "code": "test-value", "message": "test-value"},
        "required_actions": [
            {
                "type": "client_tool_call",
                "tool_call_id": "test-value",
                "tool_name": "test-value",
                "parameters": {"key": {}},
            }
        ],
        "stream_cursor": "test-value",
    }
    instance = ConversationTurn.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
