from elevenlabs.types.o_auth_2_jwt_response import OAuth2JwtResponse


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
        "auth_type": "oauth2_jwt",
        "provider": "test-value",
        "algorithm": "HS256",
        "key_id": "test-value",
        "issuer": "test-value",
        "audience": "test-value",
        "subject": "test-value",
        "expiration_seconds": 60,
        "extra_params": {"key": "test-value"},
        "extra_headers": {"key": "test-value"},
        "token_url": "test-value",
        "scopes": ["test-value"],
        "token_response_field": "access_token",
        "jwt_usage": "authorization_grant",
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
    }
    instance = OAuth2JwtResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
