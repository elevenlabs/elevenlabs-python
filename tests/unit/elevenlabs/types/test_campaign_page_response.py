from elevenlabs.types.campaign_page_response import CampaignPageResponse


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
        "campaigns": [
            {
                "campaign_id": "test-value",
                "call_name": "test-value",
                "agent_id": "test-value",
                "channel_config": {
                    "agent_phone_number_id": "test-value",
                    "channel": "phone",
                },
                "status": "draft",
                "policy": {
                    "timezone": "test-value",
                    "retry": {
                        "retry_delay_seconds": 1,
                        "max_short_retries": 0,
                        "max_total_calls": 1,
                        "max_callbacks": 0,
                        "max_redirects": 0,
                        "rotate_step_seconds": 1,
                        "max_consecutive_failures_per_number": 1,
                    },
                    "calling_periods": [
                        {
                            "weekdays": [1],
                            "intervals": [{"start": "test-value", "end": "test-value"}],
                        }
                    ],
                    "data_collection": {
                        "callback_time": "test-value",
                        "redirect_phone_number": "test-value",
                        "stop": "test-value",
                        "mappings": {"key": "test-value"},
                    },
                    "followup_context": {
                        "call_type": True,
                        "previous_conversation_id": True,
                        "previous_summary": True,
                        "previous_transcript": True,
                    },
                },
                "variant": "simple",
                "source": "ui",
                "created_at_unix": 1,
                "created_by_user_id": "test-value",
                "scheduled_time_unix": 1,
                "updated_at_unix": 1,
                "branch_id": "test-value",
                "environment": "test-value",
                "target_concurrency_limit": 1,
                "channel": "phone",
                "mode": "voice",
                "counts": {"leads": 1, "terminal_leads": 1, "open_attention": 1},
                "agent_name": "test-value",
            }
        ],
        "next_cursor": "test-value",
        "has_more": True,
    }
    instance = CampaignPageResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
