from elevenlabs.types.get_workspace_secrets_response_model import (
    GetWorkspaceSecretsResponseModel,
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
        "secrets": [
            {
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
                    "phone_numbers_has_more": True,
                    "others": ["conversation_initiation_webhook"],
                },
            }
        ],
        "next_cursor": "test-value",
    }
    instance = GetWorkspaceSecretsResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
