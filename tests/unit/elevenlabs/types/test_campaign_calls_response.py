from elevenlabs.types.campaign_calls_response import CampaignCallsResponse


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
        "calls": [
            {
                "intent_id": "test-value",
                "lead_id": "test-value",
                "intent_type": "initial",
                "cold_attempt": 1,
                "status": "queued",
                "phone_number": "test-value",
                "scheduled_time_unix": 1,
                "conversation_id": "test-value",
                "outcome": "pending",
                "call_result": "answered",
                "outcome_at_unix": 1,
                "decision_disposition": "completed",
                "collected_dynamic_variables": {"key": {}},
                "delivery": {
                    "status": "pending",
                    "stage": "queued",
                    "sent_at_unix": 1,
                    "delivered_at_unix": 1,
                    "read_at_unix": 1,
                    "replied_at_unix": 1,
                    "failed_at_unix": 1,
                    "error_message": "test-value",
                },
            }
        ],
        "next_cursor": "test-value",
        "has_more": True,
    }
    instance = CampaignCallsResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
