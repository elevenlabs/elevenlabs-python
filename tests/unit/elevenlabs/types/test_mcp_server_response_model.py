from elevenlabs.types.mcp_server_response_model import McpServerResponseModel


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
        "id": "test-value",
        "config": {
            "approval_policy": "auto_approve_all",
            "tool_approval_hashes": [
                {"tool_name": "test-value", "tool_hash": "test-value"}
            ],
            "transport": "SSE",
            "url": "test-value",
            "secret_token": {"secret_id": "test-value"},
            "request_headers": {"key": "test-value"},
            "request_meta": {"key": "test-value"},
            "auth_connection": {"auth_connection_id": "test-value"},
            "name": "test-value",
            "description": "test-value",
            "force_pre_tool_speech": True,
            "pre_tool_speech": "auto",
            "disable_interruptions": True,
            "interruption_mode": "allow",
            "tool_call_sound": "typing",
            "tool_call_sound_behavior": "auto",
            "execution_mode": "immediate",
            "large_result_handling": {
                "enabled": True,
                "max_text_result_length": 262144,
                "max_voice_result_length": 262144,
            },
            "response_timeout_secs": 5,
            "tool_config_overrides": [
                {
                    "tool_name": "test-value",
                    "force_pre_tool_speech": True,
                    "disable_interruptions": True,
                    "response_timeout_secs": 5,
                }
            ],
            "disable_compression": True,
        },
        "access_info": {
            "is_creator": True,
            "creator_name": "test-value",
            "creator_email": "test-value",
            "role": "admin",
            "anonymous_access_level_override": "admin",
            "access_source": "creator",
        },
        "dependent_agents": [
            {
                "referenced_resource_ids": ["test-value"],
                "id": "test-value",
                "name": "test-value",
                "created_at_unix_secs": 1,
                "access_level": "admin",
                "type": "available",
            }
        ],
        "metadata": {"created_at": 1, "owner_user_id": "test-value"},
    }
    instance = McpServerResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
