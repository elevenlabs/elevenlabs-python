from elevenlabs.types.mcp_servers_response_model import McpServersResponseModel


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
        "mcp_servers": [
            {
                "id": "test-value",
                "config": {
                    "url": "test-value",
                    "name": "test-value",
                    "description": "test-value",
                    "force_pre_tool_speech": True,
                    "disable_interruptions": True,
                    "response_timeout_secs": 5,
                    "disable_compression": True,
                },
                "access_info": {
                    "is_creator": True,
                    "creator_name": "test-value",
                    "creator_email": "test-value",
                    "role": "admin",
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
        ]
    }
    instance = McpServersResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
