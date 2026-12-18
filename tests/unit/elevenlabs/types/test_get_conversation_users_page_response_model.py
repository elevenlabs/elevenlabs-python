from elevenlabs.types.get_conversation_users_page_response_model import (
    GetConversationUsersPageResponseModel,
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
        "users": [
            {
                "user_id": "test-value",
                "last_contact_unix_secs": 1,
                "first_contact_unix_secs": 1,
                "conversation_count": 1,
                "last_contact_agent_id": "test-value",
                "last_contact_conversation_id": "test-value",
                "last_contact_agent_name": "test-value",
                "sentiment": {
                    "scored_conversation_count": 1,
                    "positive_count": 1,
                    "neutral_count": 1,
                    "negative_count": 1,
                    "average_sentiment_score": 1,
                    "average_frustration_score": 1,
                    "recent_scored_conversation_count": 1,
                    "recent_positive_count": 1,
                    "recent_neutral_count": 1,
                    "recent_negative_count": 1,
                    "recent_average_sentiment_score": 1,
                    "recent_average_frustration_score": 1,
                },
                "most_frustrated_conversations": [
                    {
                        "conversation_id": "test-value",
                        "agent_id": "test-value",
                        "start_time_unix_secs": 1,
                        "overall_label": "positive",
                        "overall_sentiment_score": 1,
                        "overall_frustration_score": 1,
                    }
                ],
            }
        ],
        "next_cursor": "test-value",
        "has_more": True,
    }
    instance = GetConversationUsersPageResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
