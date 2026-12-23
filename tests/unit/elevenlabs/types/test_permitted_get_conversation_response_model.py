from elevenlabs.types.permitted_get_conversation_response_model import (
    PermittedGetConversationResponseModel,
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
        "agent_id": "test-value",
        "agent_name": "test-value",
        "conversation_product": "test-value",
        "status": "initiated",
        "user_id": "test-value",
        "branch_id": "test-value",
        "version_id": "test-value",
        "metadata": {
            "start_time_unix_secs": 1,
            "accepted_time_unix_secs": 1,
            "call_duration_secs": 1,
            "queue_wait_secs": 1,
            "cost": 1,
            "deletion_settings": {
                "deletion_time_unix_secs": 1,
                "deleted_logs_at_time_unix_secs": 1,
                "deleted_audio_at_time_unix_secs": 1,
                "deleted_transcript_at_time_unix_secs": 1,
                "delete_transcript_and_pii": True,
                "delete_audio": True,
            },
            "feedback": {
                "likes": 1,
                "dislikes": 1,
                "rating": 1,
                "comment": "test-value",
            },
            "authorization_method": "invalid",
            "charging": {
                "dev_discount": True,
                "is_burst": True,
                "tier": "test-value",
                "llm_price": 1,
                "llm_charge": 1,
                "call_charge": 1,
                "platform_charge": 1,
                "platform_price": 1,
                "free_minutes_consumed": 1,
                "free_llm_dollars_consumed": 1,
                "voice_surcharge_charge": 1,
            },
            "phone_call": {
                "direction": "inbound",
                "phone_number_id": "test-value",
                "agent_number": "test-value",
                "external_number": "test-value",
                "type": "twilio",
                "stream_sid": "test-value",
                "call_sid": "test-value",
            },
            "batch_call": {
                "batch_call_id": "test-value",
                "batch_call_recipient_id": "test-value",
            },
            "campaign": {
                "campaign_id": "test-value",
                "campaign_lead_id": "test-value",
                "cold_attempt": 1,
            },
            "termination_reason": "test-value",
            "error": {"code": 1, "reason": "test-value"},
            "warnings": ["test-value"],
            "main_language": "test-value",
            "rag_usage": {"usage_count": 1, "embedding_model": "test-value"},
            "text_only": True,
            "features_usage": {
                "pii_zrm_workspace": True,
                "pii_zrm_agent": True,
                "is_livekit": True,
            },
            "eleven_assistant": {"is_eleven_assistant": True},
            "initiator_id": "test-value",
            "conversation_initiation_source": "unknown",
            "conversation_initiation_source_version": "test-value",
            "timezone": "test-value",
            "async_metadata": {
                "delivery_status": "pending",
                "delivery_timestamp": 1,
                "delivery_error": "test-value",
                "external_system": "test-value",
                "external_id": "test-value",
                "external_link": "test-value",
                "retry_count": 1,
                "last_retry_timestamp": 1,
                "last_processed_external_message_id": "test-value",
                "integration_trigger_id": "test-value",
            },
            "whatsapp": {
                "whatsapp_phone_number_id": "test-value",
                "whatsapp_user_id": "test-value",
                "awaiting_first_user_message": True,
                "customer_phone_number": "test-value",
            },
            "sms": {
                "direction": "inbound",
                "phone_number_id": "test-value",
                "sms_user_phone_number": "test-value",
                "agent_phone_number": "test-value",
            },
            "agent_created_from": "cli",
            "agent_last_updated_from": "cli",
            "voice_rewards": [{"voice_id": "test-value", "reward_usd_cents": 1}],
            "post_call_webhooks": {
                "key": {
                    "status": "delivered",
                    "reason": "not_configured",
                    "http_status_code": 1,
                    "webhook_id": "test-value",
                    "attempts": 1,
                    "updated_at_unix_secs": 1,
                }
            },
            "cost_fiat": 1,
        },
        "analysis": {
            "evaluation_criteria_results": {
                "key": {
                    "criteria_id": "test-value",
                    "name": "test-value",
                    "result": "success",
                    "rationale": "test-value",
                    "score": 1,
                    "max_score": 1,
                    "weight": 1,
                }
            },
            "data_collection_results": {
                "key": {
                    "data_collection_id": "test-value",
                    "name": "test-value",
                    "value": {},
                    "rationale": "test-value",
                }
            },
            "evaluation_criteria_results_list": [
                {
                    "criteria_id": "test-value",
                    "name": "test-value",
                    "result": "success",
                    "rationale": "test-value",
                    "score": 1,
                    "max_score": 1,
                    "weight": 1,
                }
            ],
            "data_collection_results_list": [
                {
                    "data_collection_id": "test-value",
                    "name": "test-value",
                    "value": {},
                    "rationale": "test-value",
                }
            ],
            "call_successful": "success",
            "call_success_score": 1,
            "transcript_summary": "test-value",
            "call_summary_title": "test-value",
            "scoped": [
                {
                    "scope": "conversation",
                    "source_agent_id": "test-value",
                    "source_branch_id": "test-value",
                    "successful": "success",
                    "success_score": 1,
                }
            ],
        },
        "user_message_count": 1,
        "agent_message_count": 1,
        "visited_agents": [{"agent_id": "test-value", "branch_id": "test-value"}],
        "conversation_initiation_client_data": {
            "conversation_config_override": {},
            "custom_llm_extra_body": {"key": {}},
            "user_id": "test-value",
            "source_info": {"version": "test-value"},
            "branch_id": "test-value",
            "environment": "test-value",
            "starting_workflow_node_id": "test-value",
            "procedure_ids": ["test-value"],
            "start_procedure_ids": ["test-value"],
            "dynamic_variables": {"key": {}},
        },
        "environment": "test-value",
        "conversation_id": "test-value",
        "has_audio": True,
        "has_user_audio": True,
        "has_response_audio": True,
        "has_auxiliary_audio": True,
        "transcript": [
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
                "file_input": {
                    "file_id": "test-value",
                    "original_filename": "test-value",
                    "mime_type": "test-value",
                    "file_url": "test-value",
                },
                "file_inputs": [
                    {
                        "file_id": "test-value",
                        "original_filename": "test-value",
                        "mime_type": "test-value",
                        "file_url": "test-value",
                    }
                ],
                "contextual_update_info": {
                    "context_id": "test-value",
                    "is_superseded": True,
                },
                "reasoned": True,
            }
        ],
        "tag_ids": ["test-value"],
        "otlp_traces": {"key": {}},
    }
    instance = PermittedGetConversationResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
