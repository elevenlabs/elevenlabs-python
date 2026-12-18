from elevenlabs.types.workflow_tool_nested_tools_step_model_output import (
    WorkflowToolNestedToolsStepModelOutput,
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
        "step_latency_secs": 1,
        "type": "nested_tools",
        "node_id": "test-value",
        "requests": [
            {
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
        ],
        "results": [
            {
                "request_id": "test-value",
                "tool_name": "test-value",
                "tool_id": "test-value",
                "result_value": "test-value",
                "is_error": True,
                "is_blocked": True,
                "tool_has_been_called": True,
                "tool_latency_secs": 1,
                "error_type": "test-value",
                "raw_error_message": "test-value",
            }
        ],
        "is_successful": True,
    }
    instance = WorkflowToolNestedToolsStepModelOutput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
