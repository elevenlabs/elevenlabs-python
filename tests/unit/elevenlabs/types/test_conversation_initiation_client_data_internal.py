from elevenlabs.types.conversation_initiation_client_data_internal import (
    ConversationInitiationClientDataInternal,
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
        "conversation_config_override": {
            "asr": {"keywords": ["test-value"]},
            "turn": {"noisy_environment_message": "test-value"},
            "tts": {
                "voice_id": "test-value",
                "stability": 1,
                "speed": 1,
                "similarity_boost": 1,
                "clone_strength": 1,
                "gain_db": 1,
            },
            "conversation": {"text_only": True, "max_duration_seconds": 1},
            "agent": {
                "first_message": "test-value",
                "language": "test-value",
                "max_conversation_duration_message": "test-value",
            },
        },
        "custom_llm_extra_body": {"key": {}},
        "user_id": "test-value",
        "source_info": {"source": "unknown", "version": "test-value"},
        "branch_id": "test-value",
        "environment": "test-value",
        "starting_workflow_node_id": "test-value",
        "procedure_ids": ["test-value"],
        "start_procedure_ids": ["test-value"],
        "dynamic_variables": {"key": {}},
        "tool_mock_config": {
            "mocking_strategy": "all",
            "fallback_strategy": "call_real_tool",
            "mocked_tool_names": ["test-value"],
        },
        "tool_mock_overrides": {
            "key": [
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
            ]
        },
    }
    instance = ConversationInitiationClientDataInternal.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
