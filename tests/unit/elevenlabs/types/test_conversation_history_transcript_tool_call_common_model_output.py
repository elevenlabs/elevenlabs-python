from elevenlabs.types.conversation_history_transcript_tool_call_common_model_output import (
    ConversationHistoryTranscriptToolCallCommonModelOutput,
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
        "type": "system",
        "request_id": "test-value",
        "tool_name": "test-value",
        "tool_id": "test-value",
        "params_as_json": "test-value",
        "tool_has_been_called": True,
        "tool_details": {
            "method": "test-value",
            "url": "test-value",
            "headers": {"key": "test-value"},
            "path_params": {"key": "test-value"},
            "query_params": {"key": "test-value"},
            "body": "test-value",
            "type": "webhook",
        },
    }
    instance = (
        ConversationHistoryTranscriptToolCallCommonModelOutput.model_validate_original(
            wire
        )
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
