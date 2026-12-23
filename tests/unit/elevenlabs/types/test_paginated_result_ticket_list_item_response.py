from elevenlabs.types.paginated_result_ticket_list_item_response import (
    PaginatedResultTicketListItemResponse,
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
        "results": [
            {
                "id": "test-value",
                "subject": "test-value",
                "status": "open",
                "priority": "low",
                "requester": {
                    "id": "test-value",
                    "first_name": "test-value",
                    "last_name": "test-value",
                    "full_name": "test-value",
                    "email": "test-value",
                },
                "assignee": {
                    "type": "ai_agent",
                    "id": "test-value",
                    "name": "test-value",
                },
                "secondary_assignee": {
                    "type": "ai_agent",
                    "id": "test-value",
                    "name": "test-value",
                },
                "subscribers": [
                    {
                        "type": "human_agent",
                        "id": "test-value",
                        "name": "test-value",
                        "email": "test-value",
                    }
                ],
                "tag_ids": ["test-value"],
                "sla": {
                    "metric": "first_response",
                    "duration_secs": 1,
                    "started_at_unix_secs": 1,
                    "due_at_unix_secs": 1,
                },
                "deadline_at_unix_secs": 1,
                "created_at_unix_secs": 1,
                "updated_at_unix_secs": 1,
            }
        ],
        "next_cursor": "test-value",
        "has_more": True,
    }
    instance = PaginatedResultTicketListItemResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
