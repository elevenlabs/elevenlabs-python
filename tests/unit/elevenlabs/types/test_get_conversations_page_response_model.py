from elevenlabs.types.get_conversations_page_response_model import (
    GetConversationsPageResponseModel,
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
        "conversations": [
            {
                "agent_id": "test-value",
                "branch_id": "test-value",
                "version_id": "test-value",
                "agent_name": "test-value",
                "conversation_id": "test-value",
                "start_time_unix_secs": 1,
                "call_duration_secs": 1,
                "cost": 1,
                "cost_fiat": 1,
                "message_count": 1,
                "user_message_count": 1,
                "agent_message_count": 1,
                "status": "initiated",
                "termination_reason": "test-value",
                "call_successful": "success",
                "call_success_score": 1,
                "transcript_summary": "test-value",
                "call_summary_title": "test-value",
                "main_language": "test-value",
                "conversation_initiation_source": "unknown",
                "tool_names": ["test-value"],
                "direction": "inbound",
                "user_phone_number": "test-value",
                "agent_phone_number": "test-value",
                "rating": 1,
                "sentiment_analysis": {
                    "overall_label": "positive",
                    "overall_sentiment_score": -1,
                    "overall_frustration_score": 0,
                    "min_user_sentiment_score": -1,
                    "max_user_frustration_score": 0,
                    "num_scored_user_turns": 0,
                },
                "data_collection_results": {"key": {}},
                "evaluation_criteria_results": {
                    "key": {"result": "success", "score": 1, "max_score": 1}
                },
                "tag_ids": ["test-value"],
            }
        ],
        "next_cursor": "test-value",
        "has_more": True,
    }
    instance = GetConversationsPageResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
