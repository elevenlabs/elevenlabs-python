from elevenlabs.types.environment_variables_list_response import (
    EnvironmentVariablesListResponse,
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
        "environment_variables": [
            {
                "label": "test-value",
                "created_at_unix_secs": 1,
                "updated_at_unix_secs": 1,
                "created_by_user_id": "test-value",
                "type": "string",
                "id": "test-value",
                "workspace_id": "test-value",
                "values": {"key": "test-value"},
            }
        ],
        "next_cursor": "test-value",
        "has_more": True,
    }
    instance = EnvironmentVariablesListResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
