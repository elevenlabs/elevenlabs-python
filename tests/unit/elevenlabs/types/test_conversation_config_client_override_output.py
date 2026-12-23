from elevenlabs.types.conversation_config_client_override_output import (
    ConversationConfigClientOverrideOutput,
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
        "asr": {"keywords": ["test-value"]},
        "turn": {
            "soft_timeout_config": {
                "message": "test-value",
                "additional_soft_timeout_messages": ["test-value"],
            },
            "noisy_environment_message": "test-value",
        },
        "tts": {
            "model_id": "eleven_turbo_v2",
            "voice_id": "test-value",
            "supported_voices": [
                {
                    "label": "test-value",
                    "voice_id": "test-value",
                    "description": "test-value",
                    "language": "test-value",
                    "stability": 0,
                    "speed": 0.7,
                    "similarity_boost": 0,
                    "clone_strength": 0,
                    "gain_db": -12,
                }
            ],
            "stability": 1,
            "speed": 1,
            "similarity_boost": 1,
            "clone_strength": 1,
            "gain_db": 1,
            "pronunciation_dictionary_locators": [
                {
                    "pronunciation_dictionary_id": "test-value",
                    "version_id": "test-value",
                }
            ],
        },
        "conversation": {"text_only": True, "max_duration_seconds": 1},
        "agent": {
            "first_message": "test-value",
            "language": "test-value",
            "max_conversation_duration_message": "test-value",
            "prompt": {
                "prompt": "test-value",
                "tool_ids": ["test-value"],
                "tool_ids_strict": True,
                "native_mcp_server_ids": ["test-value"],
            },
        },
    }
    instance = ConversationConfigClientOverrideOutput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
