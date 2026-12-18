from elevenlabs.types.ticket_subscribers_changed_event_response import (
    TicketSubscribersChangedEventResponse,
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
        "id": "test-value",
        "visibility": "public",
        "author": {
            "id": "test-value",
            "first_name": "test-value",
            "last_name": "test-value",
            "full_name": "test-value",
            "email": "test-value",
            "type": "requester",
        },
        "created_at_unix_secs": 1,
        "type": "subscribers_changed",
        "before": [
            {
                "type": "human_agent",
                "id": "test-value",
                "name": "test-value",
                "email": "test-value",
            }
        ],
        "after": [
            {
                "type": "human_agent",
                "id": "test-value",
                "name": "test-value",
                "email": "test-value",
            }
        ],
    }
    instance = TicketSubscribersChangedEventResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
