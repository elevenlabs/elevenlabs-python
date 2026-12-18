from elevenlabs.types.prompt_agent_api_model_workflow_override_output import (
    PromptAgentApiModelWorkflowOverrideOutput,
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
        "prompt": "test-value",
        "llm": "gpt-4o-mini",
        "reasoning_effort": "none",
        "service_tier": "standard",
        "thinking_budget": 1,
        "enable_reasoning_summary": True,
        "temperature": 1,
        "max_tokens": 1,
        "tool_ids": ["test-value"],
        "tool_ids_strict": True,
        "built_in_tools": {
            "transfer_to_agent": {
                "name": "test-value",
                "description": "test-value",
                "response_timeout_secs": 1,
                "disable_interruptions": True,
                "force_pre_tool_speech": True,
                "params": {"system_tool_type": "end_call"},
            },
            "update_state": {
                "name": "test-value",
                "description": "test-value",
                "response_timeout_secs": 1,
                "disable_interruptions": True,
                "force_pre_tool_speech": True,
                "params": {"system_tool_type": "end_call"},
            },
            "end_call": {
                "name": "test-value",
                "description": "test-value",
                "response_timeout_secs": 1,
                "disable_interruptions": True,
                "force_pre_tool_speech": True,
                "params": {"system_tool_type": "end_call"},
            },
            "language_detection": {
                "name": "test-value",
                "description": "test-value",
                "response_timeout_secs": 1,
                "disable_interruptions": True,
                "force_pre_tool_speech": True,
                "params": {"system_tool_type": "end_call"},
            },
            "transfer_to_number": {
                "name": "test-value",
                "description": "test-value",
                "response_timeout_secs": 1,
                "disable_interruptions": True,
                "force_pre_tool_speech": True,
                "params": {"system_tool_type": "end_call"},
            },
            "skip_turn": {
                "name": "test-value",
                "description": "test-value",
                "response_timeout_secs": 1,
                "disable_interruptions": True,
                "force_pre_tool_speech": True,
                "params": {"system_tool_type": "end_call"},
            },
            "play_keypad_touch_tone": {
                "name": "test-value",
                "description": "test-value",
                "response_timeout_secs": 1,
                "disable_interruptions": True,
                "force_pre_tool_speech": True,
                "params": {"system_tool_type": "end_call"},
            },
            "voicemail_detection": {
                "name": "test-value",
                "description": "test-value",
                "response_timeout_secs": 1,
                "disable_interruptions": True,
                "force_pre_tool_speech": True,
                "params": {"system_tool_type": "end_call"},
            },
        },
        "enable_parallel_tool_calls": True,
        "mcp_server_ids": ["test-value"],
        "native_mcp_server_ids": ["test-value"],
        "knowledge_base": [
            {
                "type": "file",
                "name": "test-value",
                "id": "test-value",
                "usage_mode": "prompt",
            }
        ],
        "custom_llm": {
            "url": "test-value",
            "model_id": "test-value",
            "api_key": {"secret_id": "test-value"},
            "auth_connection": {"auth_connection_id": "test-value"},
            "mtls_auth_connection": {"auth_connection_id": "test-value"},
            "request_headers": {"key": "test-value"},
            "api_version": "test-value",
            "api_type": "chat_completions",
        },
        "ignore_default_personality": True,
        "rag": {
            "enabled": True,
            "embedding_model": "e5_mistral_7b_instruct",
            "max_vector_distance": 1,
            "max_documents_length": 1,
            "max_retrieved_rag_chunks_count": 1,
            "num_candidates": 1,
            "query_rewrite_prompt_override": "test-value",
            "knowledge_base_tool_info": {},
            "include_source_urls": True,
        },
        "timezone": "test-value",
        "backup_llm_config": {"preference": "default"},
        "cascade_timeout_seconds": 1,
        "tools": [
            {
                "name": "test-value",
                "description": "test-value",
                "response_timeout_secs": 5,
                "disable_interruptions": True,
                "force_pre_tool_speech": True,
                "api_schema": {
                    "url": "test-value",
                    "auth_resolved_params": ["test-value"],
                },
                "follow_redirects": True,
                "follow_redirects_allowed_domains": ["test-value"],
                "type": "webhook",
            }
        ],
    }
    instance = PromptAgentApiModelWorkflowOverrideOutput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
