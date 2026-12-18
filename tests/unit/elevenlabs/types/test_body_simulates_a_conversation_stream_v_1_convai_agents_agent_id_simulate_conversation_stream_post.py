from elevenlabs.types.body_simulates_a_conversation_stream_v_1_convai_agents_agent_id_simulate_conversation_stream_post import (
    BodySimulatesAConversationStreamV1ConvaiAgentsAgentIdSimulateConversationStreamPost,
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
        "simulation_specification": {
            "simulated_user_config": {
                "first_message": "test-value",
                "language": "test-value",
                "hinglish_mode": True,
                "dynamic_variables": {},
                "disable_first_message_interruptions": True,
                "max_conversation_duration_message": "test-value",
            },
            "tool_mock_config": {
                "key": {"default_return_value": "test-value", "default_is_error": True}
            },
            "partial_conversation_history": [
                {
                    "role": "user",
                    "message": "test-value",
                    "llm_override": "test-value",
                    "producing_llm": "test-value",
                    "time_in_call_secs": 1,
                    "interrupted": True,
                    "ignored_as_backchannel": True,
                    "original_message": "test-value",
                    "source_event_id": 1,
                    "used_static_kb_document_ids": ["test-value"],
                    "user_identifier": "test-value",
                    "id": "test-value",
                    "created_at_unix_ms": 1,
                }
            ],
            "dynamic_variables": {"key": {}},
        },
        "extra_evaluation_criteria": [
            {
                "id": "test-value",
                "name": "test-value",
                "type": "prompt",
                "conversation_goal_prompt": "test-value",
                "use_knowledge_base": True,
                "scope": "conversation",
                "llm": "gpt-4o-mini",
                "scoring_mode": "binary",
                "max_score": 1,
                "score_instructions": "test-value",
            }
        ],
        "new_turns_limit": 100,
    }
    instance = BodySimulatesAConversationStreamV1ConvaiAgentsAgentIdSimulateConversationStreamPost.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
