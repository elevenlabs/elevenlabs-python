from elevenlabs.types.conversation_history_transcript_api_integration_webhook_tools_result_common_model_output import (
    ConversationHistoryTranscriptApiIntegrationWebhookToolsResultCommonModelOutput,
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
        "request_id": "test-value",
        "tool_name": "test-value",
        "tool_id": "test-value",
        "result_value": "test-value",
        "is_error": True,
        "is_blocked": True,
        "tool_has_been_called": True,
        "tool_latency_secs": 1,
        "error_type": "test-value",
        "raw_error_message": "test-value",
        "dynamic_variable_updates": [
            {
                "variable_name": "test-value",
                "old_value": "test-value",
                "new_value": "test-value",
                "updated_at": 1,
                "tool_name": "test-value",
                "tool_request_id": "test-value",
            }
        ],
        "type": "api_integration_webhook",
        "integration_id": "test-value",
        "credential_id": "test-value",
        "integration_connection_id": "test-value",
    }
    instance = ConversationHistoryTranscriptApiIntegrationWebhookToolsResultCommonModelOutput.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
