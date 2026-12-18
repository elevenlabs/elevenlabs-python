from elevenlabs.types.agent_topic_response_model import AgentTopicResponseModel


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
        "topic_id": "test-value",
        "label": "test-value",
        "description": "test-value",
        "conversation_count": 1,
        "parent_topic_id": "test-value",
        "x_2d": 1,
        "y_2d": 1,
        "metrics": {
            "conversation_count": 1,
            "sentiment": {"positive_count": 1, "neutral_count": 1, "negative_count": 1},
            "evaluation_criteria": [
                {
                    "criteria_id": "test-value",
                    "success_count": 1,
                    "failure_count": 1,
                    "unknown_count": 1,
                }
            ],
        },
        "success_rate": 1,
    }
    instance = AgentTopicResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
