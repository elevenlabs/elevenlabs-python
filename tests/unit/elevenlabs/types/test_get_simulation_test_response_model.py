from elevenlabs.types.get_simulation_test_response_model import (
    GetSimulationTestResponseModel,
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
        "access_info": {
            "is_creator": True,
            "creator_name": "test-value",
            "creator_email": "test-value",
            "role": "admin",
            "anonymous_access_level_override": "admin",
            "access_source": "creator",
        },
        "from_conversation_metadata": {
            "conversation_id": "test-value",
            "agent_id": "test-value",
            "branch_id": "test-value",
            "workflow_node_id": "test-value",
            "original_agent_reply": [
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
        },
        "dynamic_variables": {"key": {}},
        "chat_history": [
            {
                "role": "user",
                "agent_metadata": {
                    "agent_id": "test-value",
                    "branch_id": "test-value",
                    "workflow_node_id": "test-value",
                    "version_id": "test-value",
                },
                "message": "test-value",
                "multivoice_message": {
                    "parts": [
                        {
                            "text": "test-value",
                            "voice_label": "test-value",
                            "time_in_call_secs": 1,
                        }
                    ]
                },
                "tool_calls": [
                    {
                        "request_id": "test-value",
                        "tool_name": "test-value",
                        "tool_id": "test-value",
                        "params_as_json": "test-value",
                        "tool_has_been_called": True,
                    }
                ],
                "tool_results": [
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
                "feedback": {"score": "like", "time_in_call_secs": 1},
                "llm_override": "test-value",
                "producing_llm": "test-value",
                "time_in_call_secs": 1,
                "conversation_turn_metrics": {
                    "convai_asr_provider": "test-value",
                    "convai_tts_model": "test-value",
                    "convai_tts_cascade": "test-value",
                    "voice_id": "test-value",
                    "language": "test-value",
                },
                "rag_retrieval_info": {
                    "chunks": [
                        {
                            "document_id": "test-value",
                            "chunk_id": "test-value",
                            "vector_distance": 1,
                        }
                    ],
                    "embedding_model": "e5_mistral_7b_instruct",
                    "retrieval_query": "test-value",
                    "rag_latency_secs": 1,
                    "used_chunk_ids": ["test-value"],
                },
                "llm_usage": {},
                "interrupted": True,
                "ignored_as_backchannel": True,
                "platform_event": "user_turn_timeout",
                "original_message": "test-value",
                "reasoning": [{"summary": "test-value", "provider_redact": True}],
                "source_medium": "audio",
                "source_event_id": 1,
                "used_static_kb_document_ids": ["test-value"],
                "user_identifier": "test-value",
                "id": "test-value",
                "created_at_unix_ms": 1,
                "triggered_guardrails": [
                    {"guardrail_type": "custom", "guardrail_name": "test-value"}
                ],
            }
        ],
        "conversation_initiation_source": "unknown",
        "environment": "test-value",
        "type": "simulation",
        "success_condition": "test-value",
        "success_conditions": ["test-value"],
        "simulation_scenario": "test-value",
        "simulation_max_turns": 1,
        "simulation_environment": "test-value",
        "tool_mock_config": {
            "mocking_strategy": "all",
            "fallback_strategy": "call_real_tool",
            "mocked_tool_ids": ["test-value"],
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
        "evaluation_model": "gpt-4o-mini",
        "simulated_user_model": "gpt-4o-mini",
        "id": "test-value",
        "name": "test-value",
    }
    instance = GetSimulationTestResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
