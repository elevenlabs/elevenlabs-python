from elevenlabs.types.mcp_tool_config_input import McpToolConfigInput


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
        "name": "test-value",
        "description": "test-value",
        "response_timeout_secs": 5,
        "disable_interruptions": True,
        "interruption_mode": "allow",
        "force_pre_tool_speech": True,
        "pre_tool_speech": "auto",
        "assignments": [
            {
                "source": "response",
                "dynamic_variable": "test-value",
                "value_path": "test-value",
                "sanitize": True,
                "preserve_native_type": True,
            }
        ],
        "tool_call_sound": "typing",
        "tool_call_sound_behavior": "auto",
        "tool_error_handling_mode": "auto",
        "large_result_handling": {
            "enabled": True,
            "max_text_result_length": 262144,
            "max_voice_result_length": 262144,
        },
        "integration_type": "mcp_server",
        "parameters": {
            "property_kind": "array",
            "description": "test-value",
            "dynamic_variable": "test-value",
            "constant_value": {"key": {}},
            "is_omitted": True,
            "type": "object",
            "required": ["test-value"],
            "properties": {
                "key": {
                    "type": "boolean",
                    "description": "test-value",
                    "enum": ["test-value"],
                    "is_system_provided": True,
                    "dynamic_variable": "test-value",
                    "allowed_values_dynamic_variable": "test-value",
                    "is_omitted": True,
                }
            },
            "required_constraints": {},
            "additional_properties": {
                "type": "boolean",
                "description": "test-value",
                "enum": ["test-value"],
                "is_system_provided": True,
                "dynamic_variable": "test-value",
                "allowed_values_dynamic_variable": "test-value",
                "is_omitted": True,
            },
        },
        "approval_policy": "auto_approve_all",
        "mcp_tool_name": "test-value",
        "mcp_tool_description": "test-value",
        "mcp_server_id": "test-value",
        "mcp_server_name": "test-value",
        "mcp_input_schema": {"key": {}},
        "execution_mode": "immediate",
        "input_overrides": {
            "key": {"constant_value": "test-value", "source": "constant"}
        },
    }
    instance = McpToolConfigInput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
