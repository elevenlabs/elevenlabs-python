from elevenlabs.types.permitted_built_in_tools_workflow_override import (
    PermittedBuiltInToolsWorkflowOverride,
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
        "transfer_to_agent": {
            "type": "system",
            "name": "test-value",
            "description": "test-value",
            "response_timeout_secs": 1,
            "disable_interruptions": True,
            "interruption_mode": "allow",
            "force_pre_tool_speech": True,
            "pre_tool_speech": "auto",
            "assignments": [
                {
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
            "params": {"system_tool_type": "end_call"},
        },
        "update_state": {
            "type": "system",
            "name": "test-value",
            "description": "test-value",
            "response_timeout_secs": 1,
            "disable_interruptions": True,
            "interruption_mode": "allow",
            "force_pre_tool_speech": True,
            "pre_tool_speech": "auto",
            "assignments": [
                {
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
            "params": {"system_tool_type": "end_call"},
        },
        "end_call": {
            "type": "system",
            "name": "test-value",
            "description": "test-value",
            "response_timeout_secs": 1,
            "disable_interruptions": True,
            "interruption_mode": "allow",
            "force_pre_tool_speech": True,
            "pre_tool_speech": "auto",
            "assignments": [
                {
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
            "params": {"system_tool_type": "end_call"},
        },
        "language_detection": {
            "type": "system",
            "name": "test-value",
            "description": "test-value",
            "response_timeout_secs": 1,
            "disable_interruptions": True,
            "interruption_mode": "allow",
            "force_pre_tool_speech": True,
            "pre_tool_speech": "auto",
            "assignments": [
                {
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
            "params": {"system_tool_type": "end_call"},
        },
        "transfer_to_number": {
            "type": "system",
            "name": "test-value",
            "description": "test-value",
            "response_timeout_secs": 1,
            "disable_interruptions": True,
            "interruption_mode": "allow",
            "force_pre_tool_speech": True,
            "pre_tool_speech": "auto",
            "assignments": [
                {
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
            "params": {"system_tool_type": "end_call"},
        },
        "skip_turn": {
            "type": "system",
            "name": "test-value",
            "description": "test-value",
            "response_timeout_secs": 1,
            "disable_interruptions": True,
            "interruption_mode": "allow",
            "force_pre_tool_speech": True,
            "pre_tool_speech": "auto",
            "assignments": [
                {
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
            "params": {"system_tool_type": "end_call"},
        },
        "play_keypad_touch_tone": {
            "type": "system",
            "name": "test-value",
            "description": "test-value",
            "response_timeout_secs": 1,
            "disable_interruptions": True,
            "interruption_mode": "allow",
            "force_pre_tool_speech": True,
            "pre_tool_speech": "auto",
            "assignments": [
                {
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
            "params": {"system_tool_type": "end_call"},
        },
        "voicemail_detection": {
            "type": "system",
            "name": "test-value",
            "description": "test-value",
            "response_timeout_secs": 1,
            "disable_interruptions": True,
            "interruption_mode": "allow",
            "force_pre_tool_speech": True,
            "pre_tool_speech": "auto",
            "assignments": [
                {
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
            "params": {"system_tool_type": "end_call"},
        },
    }
    instance = PermittedBuiltInToolsWorkflowOverride.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
