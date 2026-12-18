from elevenlabs.types.async_conversation_metadata import AsyncConversationMetadata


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
        "delivery_status": "pending",
        "delivery_timestamp": 1,
        "delivery_error": "test-value",
        "external_system": "test-value",
        "external_id": "test-value",
        "external_link": "test-value",
        "retry_count": 1,
        "last_retry_timestamp": 1,
        "last_processed_external_message_id": "test-value",
        "integration_trigger_id": "test-value",
        "platform_metadata": {
            "thread_id": "test-value",
            "workspace_id": "test-value",
            "conversation_initiation_source": "plain_integration",
        },
    }
    instance = AsyncConversationMetadata.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
