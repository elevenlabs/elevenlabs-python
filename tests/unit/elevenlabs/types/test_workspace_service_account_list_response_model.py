from elevenlabs.types.workspace_service_account_list_response_model import (
    WorkspaceServiceAccountListResponseModel,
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
        "service-accounts": [
            {
                "service_account_user_id": "test-value",
                "name": "test-value",
                "created_at_unix": 1,
                "api-keys": [
                    {
                        "name": "test-value",
                        "hint": "test-value",
                        "key_id": "test-value",
                        "service_account_user_id": "test-value",
                        "created_at_unix": 1,
                        "is_disabled": True,
                        "character_limit": 1,
                        "character_count": 1,
                        "hashed_xi_api_key": "test-value",
                        "allowed_ips": ["test-value"],
                        "third_party_disable_allowed": True,
                        "expires_at_unix": 1,
                    }
                ],
                "default_sharing_groups": [
                    {
                        "group": {
                            "name": "test-value",
                            "id": "test-value",
                            "members": ["test-value"],
                            "permissions": ["text_to_speech"],
                            "character_count": 1,
                            "is_scim_synced": True,
                            "scim_frozen": True,
                        },
                        "permission_level": "admin",
                    }
                ],
            }
        ]
    }
    instance = WorkspaceServiceAccountListResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
