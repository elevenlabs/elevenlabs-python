from elevenlabs.types.conv_ai_workspace_stored_secret_config import (
    ConvAiWorkspaceStoredSecretConfig,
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
        "type": "stored",
        "secret_id": "test-value",
        "name": "test-value",
        "used_by": {
            "tools": [
                {
                    "id": "test-value",
                    "name": "test-value",
                    "created_at_unix_secs": 1,
                    "access_level": "admin",
                    "type": "available",
                }
            ],
            "tools_has_more": True,
            "agents": [
                {
                    "referenced_resource_ids": ["test-value"],
                    "id": "test-value",
                    "name": "test-value",
                    "created_at_unix_secs": 1,
                    "access_level": "admin",
                    "type": "available",
                }
            ],
            "agents_has_more": True,
            "phone_numbers": [
                {
                    "phone_number_id": "test-value",
                    "phone_number": "test-value",
                    "label": "test-value",
                    "provider": "twilio",
                }
            ],
            "phone_numbers_has_more": True,
            "mcp_servers": [
                {
                    "id": "test-value",
                    "name": "test-value",
                    "created_at_unix_secs": 1,
                    "access_level": "admin",
                    "type": "available",
                }
            ],
            "others": ["conversation_initiation_webhook"],
        },
    }
    instance = ConvAiWorkspaceStoredSecretConfig.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
