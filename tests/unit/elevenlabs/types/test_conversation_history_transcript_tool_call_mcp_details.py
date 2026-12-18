from elevenlabs.types.conversation_history_transcript_tool_call_mcp_details import (
    ConversationHistoryTranscriptToolCallMcpDetails,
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
        "type": "mcp",
        "mcp_server_id": "test-value",
        "mcp_server_name": "test-value",
        "integration_type": "test-value",
        "parameters": {"key": "test-value"},
        "approval_policy": "test-value",
        "requires_approval": True,
        "mcp_tool_name": "test-value",
        "mcp_tool_description": "test-value",
    }
    instance = ConversationHistoryTranscriptToolCallMcpDetails.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
