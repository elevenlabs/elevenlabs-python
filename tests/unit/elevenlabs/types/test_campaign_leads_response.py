from elevenlabs.types.campaign_leads_response import CampaignLeadsResponse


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
        "leads": [
            {
                "lead_id": "test-value",
                "recipient_id": "test-value",
                "phone_number": "test-value",
                "phone_numbers": ["test-value"],
                "phone_numbers_index": 1,
                "timezone_override": "test-value",
                "user_id": "test-value",
                "attempt_count": 1,
                "failure_count": 1,
                "callback_count": 1,
                "redirect_count": 1,
                "do_not_call": True,
                "terminal_disposition": "campaign_ended",
                "created_at_unix": 1,
                "updated_at_unix": 1,
                "dynamic_variables": {"key": {}},
                "overrides": {
                    "language": "test-value",
                    "first_message": "test-value",
                    "prompt": "test-value",
                    "voice_id": "test-value",
                },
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
    instance = CampaignLeadsResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
