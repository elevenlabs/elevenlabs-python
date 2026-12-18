from elevenlabs.types.campaign_config_output import CampaignConfigOutput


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
                    "weekdays": [0],
                    "intervals": [{"start": "test-value", "end": "test-value"}],
                }
            ],
            "date_overrides": [
                {
                    "start_date": "test-value",
                    "end_date": "test-value",
                    "name": "test-value",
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
        "agent_policies": {
            "key": {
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
                        "weekdays": [0],
                        "intervals": [{"start": "test-value", "end": "test-value"}],
                    }
                ],
                "date_overrides": [
                    {
                        "start_date": "test-value",
                        "end_date": "test-value",
                        "name": "test-value",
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
            }
        },
        "whatsapp_voice_policy": {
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
                    "weekdays": [0],
                    "intervals": [{"start": "test-value", "end": "test-value"}],
                }
            ],
            "date_overrides": [
                {
                    "start_date": "test-value",
                    "end_date": "test-value",
                    "name": "test-value",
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
    }
    instance = CampaignConfigOutput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
