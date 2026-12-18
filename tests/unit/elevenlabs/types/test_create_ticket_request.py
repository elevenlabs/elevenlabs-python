from elevenlabs.types.create_ticket_request import CreateTicketRequest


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
        "requester": {"value": "test-value", "type": "user_id"},
        "author": {"type": "requester"},
        "subject": "test-value",
        "description": "test-value",
        "priority": "low",
        "deadline_at_unix_secs": 1,
        "tag_ids": ["test-value"],
        "assignee": {"id": "test-value", "type": "ai_agent"},
        "secondary_assignee": {"id": "test-value", "type": "ai_agent"},
        "subscribers": [{"type": "human_agent", "id": "test-value"}],
    }
    instance = CreateTicketRequest.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
