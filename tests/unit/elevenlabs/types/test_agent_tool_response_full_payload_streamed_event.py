from elevenlabs.types.agent_tool_response_full_payload_streamed_event import (
    AgentToolResponseFullPayloadStreamedEvent,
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
        "agent_tool_response_full_payload": {
            "tool_name": "test-value",
            "tool_call_id": "test-value",
            "tool_type": "test-value",
            "is_error": True,
            "is_blocked": True,
            "event_id": 1,
            "is_called": True,
            "full_tool_result": "test-value",
            "truncated": True,
            "status": "success",
        },
        "type": "agent_tool_response_full_payload",
    }
    instance = AgentToolResponseFullPayloadStreamedEvent.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
