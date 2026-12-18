from elevenlabs.types.agent_config import AgentConfig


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
        "first_message": "test-value",
        "language": "test-value",
        "hinglish_mode": True,
        "dynamic_variables": {},
        "disable_first_message_interruptions": True,
        "max_conversation_duration_message": "test-value",
        "text_behavior_overrides": {
            "key": {
                "verbosity": "auto",
                "output_format": "mp3_22050_32",
                "interaction_budget": "realtime",
            }
        },
        "subagent_config": {
            "agents": [
                {
                    "timeout_secs": 10,
                    "agent_id": "test-value",
                    "branch_id": "test-value",
                    "description": "test-value",
                }
            ],
            "self_subagent": {"timeout_secs": 10, "description": "test-value"},
            "pre_tool_speech": "force",
        },
        "prompt": {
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
            "built_in_tools": {},
            "enable_parallel_tool_calls": True,
            "mcp_server_ids": ["test-value"],
            "native_mcp_server_ids": ["test-value"],
            "knowledge_base": [
                {"type": "file", "name": "test-value", "id": "test-value"}
            ],
            "custom_llm": {
                "url": "test-value",
                "model_id": "test-value",
                "api_version": "test-value",
            },
            "ignore_default_personality": True,
            "rag": {
                "enabled": True,
                "max_vector_distance": 1,
                "max_documents_length": 1,
                "max_retrieved_rag_chunks_count": 20,
                "num_candidates": 10000,
                "query_rewrite_prompt_override": "test-value",
                "include_source_urls": True,
            },
            "timezone": "test-value",
            "backup_llm_config": {"preference": "default"},
            "cascade_timeout_seconds": 2,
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
        },
    }
    instance = AgentConfig.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
