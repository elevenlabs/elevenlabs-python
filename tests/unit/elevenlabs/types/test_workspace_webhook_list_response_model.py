from elevenlabs.types.workspace_webhook_list_response_model import (
    WorkspaceWebhookListResponseModel,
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
        "webhooks": [
            {
                "name": "test-value",
                "webhook_id": "test-value",
                "webhook_url": "test-value",
                "is_disabled": True,
                "is_auto_disabled": True,
                "created_at_unix": 1,
                "auth_type": "hmac",
                "usage": [{"usage_type": "ConvAI Agent Settings"}],
                "events": ["voice_library_removal_notice"],
                "most_recent_failure_error_code": 1,
                "most_recent_failure_timestamp": 1,
            }
        ]
    }
    instance = WorkspaceWebhookListResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
