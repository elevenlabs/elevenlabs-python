from elevenlabs.types.smb_tool_config import SmbToolConfig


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
        "type": "smb",
        "name": "test-value",
        "description": "test-value",
        "response_timeout_secs": 1,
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
        "human_description": "test-value",
        "enabled": True,
        "params": {"smb_tool_type": "search_clients"},
    }
    instance = SmbToolConfig.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
