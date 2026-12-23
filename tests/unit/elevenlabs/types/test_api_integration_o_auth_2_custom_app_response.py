from elevenlabs.types.api_integration_o_auth_2_custom_app_response import (
    ApiIntegrationOAuth2CustomAppResponse,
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
        "name": "test-value",
        "auth_type": "api_integration_oauth2_custom_app",
        "provider": "test-value",
        "token_url": "test-value",
        "scopes": ["test-value"],
        "scope_separator": " ",
        "expires_at": "test-value",
        "integration_id": "test-value",
        "credential_id": "test-value",
        "client_id": "test-value",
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
    instance = ApiIntegrationOAuth2CustomAppResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
