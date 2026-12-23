from elevenlabs.types.messages_search_result import MessagesSearchResult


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
        "conversation_id": "test-value",
        "agent_id": "test-value",
        "agent_name": "test-value",
        "transcript_index": 1,
        "chunk_text": "test-value",
        "chunk_highlights": [{"value": "test-value", "is_hit": True}],
        "score": 1,
        "conversation_start_time_unix_secs": 1,
    }
    instance = MessagesSearchResult.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
