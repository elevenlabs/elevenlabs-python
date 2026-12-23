from elevenlabs.types.conversation_history_metadata_common_model import (
    ConversationHistoryMetadataCommonModel,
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
            "type": "thumbs",
            "overall_score": "like",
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
            "campaign": {
                "campaign_id": "test-value",
                "campaign_lead_id": "test-value",
                "cold_attempt": 1,
            },
        },
        "campaign": {
            "campaign_id": "test-value",
            "campaign_lead_id": "test-value",
            "cold_attempt": 1,
            "conversation_type": "initial",
        },
        "termination_reason": "test-value",
        "error": {"code": 1, "reason": "test-value"},
        "warnings": ["test-value"],
        "main_language": "test-value",
        "rag_usage": {"usage_count": 1, "embedding_model": "test-value"},
        "text_only": True,
        "features_usage": {
            "language_detection": {"enabled": True, "used": True},
            "transfer_to_agent": {"enabled": True, "used": True},
            "transfer_to_number": {"enabled": True, "used": True},
            "multivoice": {"enabled": True, "used": True},
            "dtmf_tones": {"enabled": True, "used": True},
            "external_mcp_servers": {"enabled": True, "used": True},
            "pii_zrm_workspace": True,
            "pii_zrm_agent": True,
            "tool_dynamic_variable_updates": {"enabled": True, "used": True},
            "is_livekit": True,
            "voicemail_detection": {"enabled": True, "used": True},
            "dtmf_input": {"enabled": True, "used": True},
            "workflow": {"enabled": True},
            "agent_testing": {
                "enabled": True,
                "tests_ran_after_last_modification": True,
                "tests_ran_in_last_7_days": True,
            },
            "versioning": {"enabled": True, "used": True},
            "file_input": {"enabled": True, "used": True},
            "freeform_procedure": {"enabled": True, "used": True},
            "structured_procedure": {"enabled": True, "used": True},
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
            "platform_metadata": {
                "thread_id": "test-value",
                "workspace_id": "test-value",
                "conversation_initiation_source": "plain_integration",
            },
        },
        "whatsapp": {
            "direction": "inbound",
            "whatsapp_phone_number_id": "test-value",
            "whatsapp_user_id": "test-value",
            "awaiting_first_user_message": True,
            "recipient": {"phone": "test-value", "bsuid": "test-value"},
            "call_permission_request": {
                "state": "blocked",
                "requested_at_unix": 1,
                "responded_at_unix": 1,
                "permanent": True,
                "granted_by_user_call": True,
            },
            "call_result": "answered",
            "opening_message": {
                "template_name": "test-value",
                "wamid": "test-value",
                "sent_at_unix": 1,
                "delivered_at_unix": 1,
                "read_at_unix": 1,
                "replied_at_unix": 1,
                "failed_at_unix": 1,
                "error_code": "test-value",
                "pricing_category": "test-value",
                "billable": True,
            },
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
    }
    instance = ConversationHistoryMetadataCommonModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
