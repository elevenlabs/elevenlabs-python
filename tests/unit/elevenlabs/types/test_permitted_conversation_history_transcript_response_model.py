from elevenlabs.types.permitted_conversation_history_transcript_response_model import (
    PermittedConversationHistoryTranscriptResponseModel,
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
                "type": "system",
                "request_id": "test-value",
                "tool_name": "test-value",
                "tool_id": "test-value",
                "params_as_json": "test-value",
                "tool_has_been_called": True,
                "tool_details": {
                    "method": "test-value",
                    "url": "test-value",
                    "headers": {"key": "test-value"},
                    "path_params": {"key": "test-value"},
                    "query_params": {"key": "test-value"},
                    "body": "test-value",
                    "type": "webhook",
                },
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
            "metrics": {"key": {"elapsed_time": 1}},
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
        "contextual_update_info": {"context_id": "test-value", "is_superseded": True},
        "reasoned": True,
    }
    instance = (
        PermittedConversationHistoryTranscriptResponseModel.model_validate_original(
            wire
        )
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
