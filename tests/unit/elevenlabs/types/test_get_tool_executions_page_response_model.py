from elevenlabs.types.get_tool_executions_page_response_model import (
    GetToolExecutionsPageResponseModel,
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
        "executions": [
            {
                "tool_id": "test-value",
                "tool_request_id": "test-value",
                "conversation_id": "test-value",
                "agent_id": "test-value",
                "branch_id": "test-value",
                "timestamp": 1,
                "latency_secs": 1,
                "is_error": True,
                "request_payload": "test-value",
                "response_payload": "test-value",
                "error_message": "test-value",
                "error_type": "test-value",
                "id": "test-value",
                "tool_call_details": {
                    "method": "test-value",
                    "url": "test-value",
                    "headers": {"key": "test-value"},
                    "path_params": {"key": "test-value"},
                    "query_params": {"key": "test-value"},
                    "body": "test-value",
                    "type": "webhook",
                },
            }
        ],
        "next_cursor": "test-value",
        "has_more": True,
    }
    instance = GetToolExecutionsPageResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
