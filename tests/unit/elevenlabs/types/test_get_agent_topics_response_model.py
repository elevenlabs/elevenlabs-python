from elevenlabs.types.get_agent_topics_response_model import GetAgentTopicsResponseModel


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
        "topics": [
            {
                "topic_id": "test-value",
                "label": "test-value",
                "description": "test-value",
                "conversation_count": 1,
                "parent_topic_id": "test-value",
                "x_2d": 1,
                "y_2d": 1,
                "metrics": {"conversation_count": 1},
                "success_rate": 1,
            }
        ],
        "window_start_unix_secs": 1,
        "window_end_unix_secs": 1,
        "aggregated_run_count": 1,
        "has_more": True,
        "next_cursor": "test-value",
    }
    instance = GetAgentTopicsResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
