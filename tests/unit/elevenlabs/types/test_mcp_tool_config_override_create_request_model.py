from elevenlabs.types.mcp_tool_config_override_create_request_model import (
    McpToolConfigOverrideCreateRequestModel,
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
                "source": "response",
                "dynamic_variable": "test-value",
                "value_path": "test-value",
                "sanitize": True,
                "preserve_native_type": True,
            }
        ],
        "input_overrides": {
            "key": {"constant_value": "test-value", "source": "constant"}
        },
        "response_mocks": [
            {
                "parameter_conditions": [
                    {
                        "eval": {"type": "llm", "description": "test-value"},
                        "path": "test-value",
                    }
                ],
                "mock_result": "test-value",
                "is_error": True,
            }
        ],
        "tool_name": "test-value",
    }
    instance = McpToolConfigOverrideCreateRequestModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
