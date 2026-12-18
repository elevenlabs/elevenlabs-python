from elevenlabs.types.realtime_conversation_group_response_model import (
    RealtimeConversationGroupResponseModel,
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
        "title": "test-value",
        "description": "test-value",
        "access_info": {
            "is_creator": True,
            "creator_name": "test-value",
            "creator_email": "test-value",
            "role": "admin",
            "anonymous_access_level_override": "admin",
            "access_source": "creator",
        },
        "sharing": {
            "people_count": 1,
            "shared_with_everyone": True,
            "everyone_role": "admin",
        },
        "created_at_unix_secs": 1,
    }
    instance = RealtimeConversationGroupResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
