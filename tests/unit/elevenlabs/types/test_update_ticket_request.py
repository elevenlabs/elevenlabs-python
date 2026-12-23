from elevenlabs.types.update_ticket_request import UpdateTicketRequest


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
        "archived": True,
        "subject": "test-value",
        "status": "open",
        "priority": "low",
        "deadline_at_unix_secs": 1,
        "tag_ids": ["test-value"],
        "assignee": {"id": "test-value", "type": "ai_agent"},
        "secondary_assignee": {"id": "test-value", "type": "ai_agent"},
        "subscribers": [{"type": "human_agent", "id": "test-value"}],
    }
    instance = UpdateTicketRequest.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
