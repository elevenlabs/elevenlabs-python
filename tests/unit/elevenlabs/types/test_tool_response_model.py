from elevenlabs.types.tool_response_model import ToolResponseModel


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
        "tool_config": {
            "name": "test-value",
            "description": "test-value",
            "response_timeout_secs": 5,
            "disable_interruptions": True,
            "force_pre_tool_speech": True,
            "api_schema": {"url": "test-value", "auth_resolved_params": ["test-value"]},
            "follow_redirects": True,
            "follow_redirects_allowed_domains": ["test-value"],
            "type": "webhook",
        },
        "access_info": {
            "is_creator": True,
            "creator_name": "test-value",
            "creator_email": "test-value",
            "role": "admin",
            "anonymous_access_level_override": "admin",
            "access_source": "creator",
        },
        "usage_stats": {"total_calls": 1, "avg_latency_secs": 1},
        "response_mocks": [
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
        ],
    }
    instance = ToolResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
