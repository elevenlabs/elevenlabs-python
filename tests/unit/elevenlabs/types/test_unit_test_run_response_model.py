from elevenlabs.types.unit_test_run_response_model import UnitTestRunResponseModel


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
        "test_run_id": "test-value",
        "test_info": {
            "dynamic_variables": {"key": {}},
            "environment": "test-value",
            "success_condition": "test-value",
            "type": "llm",
        },
        "test_invocation_id": "test-value",
        "agent_id": "test-value",
        "branch_id": "test-value",
        "version_id": "test-value",
        "ran_against_draft": True,
        "workflow_node_id": "test-value",
        "status": "pending",
        "agent_responses": [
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
        "triggered_guardrails": [
            {
                "guardrail_type": "custom",
                "guardrail_name": "test-value",
                "procedure": {
                    "procedure_id": "test-value",
                    "version_id": "test-value",
                    "procedure_name": "test-value",
                },
                "execution_mode": "streaming",
                "guardrail_details": {"rationale": "test-value", "type": "llm"},
            }
        ],
        "test_id": "test-value",
        "test_name": "test-value",
        "condition_result": {
            "result": "success",
            "rationale": {"messages": ["test-value"], "summary": "test-value"},
        },
        "last_updated_at_unix": 1,
        "metadata": {
            "workspace_id": "test-value",
            "test_name": "test-value",
            "ran_by_user_email": "test-value",
            "test_type": "llm",
        },
        "root_folder_id": "test-value",
        "root_folder_name": "test-value",
        "environment": "test-value",
        "credits_used": 1,
        "charging": {
            "dev_discount": True,
            "is_burst": True,
            "tier": "test-value",
            "llm_usage": {},
            "llm_price": 1,
            "llm_charge": 1,
            "call_charge": 1,
            "platform_charge": 1,
            "platform_usage": {},
            "platform_price": 1,
            "free_minutes_consumed": 1,
            "free_llm_dollars_consumed": 1,
            "tts_usage": {
                "primary_tts_model": "test-value",
                "total_audio_output_seconds": 1,
                "total_characters": 1,
            },
            "asr_usage": {
                "asr_model": "test-value",
                "total_transcription_calls": 1,
                "total_audio_input_seconds": 1,
            },
            "analysis": {
                "total": {
                    "price": 1,
                    "charge": 1,
                    "runs": 1,
                    "price_per_feature": {"key": 1},
                    "charge_per_feature": {"key": 1},
                },
                "last_run": {
                    "price": 1,
                    "charge": 1,
                    "price_per_feature": {"key": 1},
                    "charge_per_feature": {"key": 1},
                },
            },
            "voice_surcharge_charge": 1,
        },
    }
    instance = UnitTestRunResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
