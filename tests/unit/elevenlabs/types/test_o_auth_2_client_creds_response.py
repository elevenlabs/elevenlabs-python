from elevenlabs.types.o_auth_2_client_creds_response import OAuth2ClientCredsResponse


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
        "name": "test-value",
        "auth_type": "oauth2_client_credentials",
        "provider": "test-value",
        "client_id": "test-value",
        "token_url": "test-value",
        "scopes": ["test-value"],
        "extra_params": {"key": "test-value"},
        "basic_auth_in_header": True,
        "id": "test-value",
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
            "mcp_servers": [
                {
                    "id": "test-value",
                    "name": "test-value",
                    "created_at_unix_secs": 1,
                    "access_level": "admin",
                    "type": "available",
                }
            ],
            "integration_connections": [{"id": "test-value", "name": "test-value"}],
            "environment_variables": [{"id": "test-value", "label": "test-value"}],
        },
        "status": "active",
        "status_detail": "test-value",
        "status_updated_at": "test-value",
        "custom_headers": {"key": "test-value"},
    }
    instance = OAuth2ClientCredsResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
