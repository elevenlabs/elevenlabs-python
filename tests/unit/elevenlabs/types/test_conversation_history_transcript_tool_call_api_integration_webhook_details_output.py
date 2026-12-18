from elevenlabs.types.conversation_history_transcript_tool_call_api_integration_webhook_details_output import (
    ConversationHistoryTranscriptToolCallApiIntegrationWebhookDetailsOutput,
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
        "type": "api_integration_webhook",
        "integration_id": "test-value",
        "credential_id": "test-value",
        "integration_connection_id": "test-value",
        "webhook_details": {
            "type": "webhook",
            "method": "test-value",
            "url": "test-value",
            "headers": {"key": "test-value"},
            "path_params": {"key": "test-value"},
            "query_params": {"key": "test-value"},
            "body": "test-value",
        },
        "function_details": {"resolved_parameters": {"key": "test-value"}},
    }
    instance = ConversationHistoryTranscriptToolCallApiIntegrationWebhookDetailsOutput.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
