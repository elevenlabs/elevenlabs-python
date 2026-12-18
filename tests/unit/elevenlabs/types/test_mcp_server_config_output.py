from elevenlabs.types.mcp_server_config_output import McpServerConfigOutput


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
        "approval_policy": "auto_approve_all",
        "tool_approval_hashes": [
            {
                "tool_name": "test-value",
                "tool_hash": "test-value",
                "approval_policy": "auto_approved",
            }
        ],
        "transport": "SSE",
        "url": "test-value",
        "secret_token": {"secret_id": "test-value"},
        "request_headers": {"key": "test-value"},
        "request_meta": {"key": "test-value"},
        "auth_connection": {"auth_connection_id": "test-value"},
        "name": "test-value",
        "description": "test-value",
        "force_pre_tool_speech": True,
        "pre_tool_speech": "auto",
        "disable_interruptions": True,
        "interruption_mode": "allow",
        "tool_call_sound": "typing",
        "tool_call_sound_behavior": "auto",
        "execution_mode": "immediate",
        "large_result_handling": {
            "enabled": True,
            "max_text_result_length": 262144,
            "max_voice_result_length": 262144,
        },
        "response_timeout_secs": 5,
        "tool_config_overrides": [
            {
                "tool_name": "test-value",
                "force_pre_tool_speech": True,
                "pre_tool_speech": "auto",
                "disable_interruptions": True,
                "interruption_mode": "allow",
                "tool_call_sound": "typing",
                "tool_call_sound_behavior": "auto",
                "execution_mode": "immediate",
                "large_result_handling": {
                    "enabled": True,
                    "max_text_result_length": 262144,
                    "max_voice_result_length": 262144,
                },
                "response_timeout_secs": 5,
                "assignments": [
                    {
                        "dynamic_variable": "test-value",
                        "value_path": "test-value",
                        "sanitize": True,
                        "preserve_native_type": True,
                    }
                ],
                "input_overrides": {
                    "key": {"constant_value": "test-value", "source": "constant"}
                },
                "response_mocks": [{"mock_result": "test-value", "is_error": True}],
            }
        ],
        "disable_compression": True,
    }
    instance = McpServerConfigOutput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
