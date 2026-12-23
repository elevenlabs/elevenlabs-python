from elevenlabs.types.export_user_memory_response_model import (
    ExportUserMemoryResponseModel,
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
        "agent_id": "test-value",
        "user_id": "test-value",
        "exported_at_unix_secs": 1,
        "entities": [
            {
                "id": "test-value",
                "name": "test-value",
                "type": "test-value",
                "is_user": True,
                "relations": [
                    {
                        "id": "test-value",
                        "attribute": "test-value",
                        "text": "test-value",
                        "valid_from": "test-value",
                        "valid_to": "test-value",
                        "learned_at_unix_secs": 1,
                        "invalidated_at_unix_secs": 1,
                        "reference_count": 1,
                        "last_seen_conversation_id": "test-value",
                    }
                ],
                "facts": [
                    {
                        "id": "test-value",
                        "attribute": "test-value",
                        "text": "test-value",
                        "valid_from": "test-value",
                        "valid_to": "test-value",
                        "learned_at_unix_secs": 1,
                        "invalidated_at_unix_secs": 1,
                        "reference_count": 1,
                        "last_seen_conversation_id": "test-value",
                    }
                ],
                "events": [
                    {
                        "id": "test-value",
                        "attribute": "test-value",
                        "text": "test-value",
                        "valid_from": "test-value",
                        "valid_to": "test-value",
                        "learned_at_unix_secs": 1,
                        "invalidated_at_unix_secs": 1,
                        "reference_count": 1,
                        "last_seen_conversation_id": "test-value",
                    }
                ],
            }
        ],
    }
    instance = ExportUserMemoryResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
