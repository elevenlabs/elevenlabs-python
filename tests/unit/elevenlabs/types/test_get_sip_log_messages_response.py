from elevenlabs.types.get_sip_log_messages_response import GetSipLogMessagesResponse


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
        "sip_messages": [
            {
                "call_id": "test-value",
                "phone_numbers": ["test-value"],
                "local_address": "test-value",
                "remote_address": "test-value",
                "transport": "test-value",
                "raw_message": "test-value",
                "error_message": "test-value",
                "direction": "in",
                "created_at_unix_micro": 1,
            }
        ],
        "next_cursor": "test-value",
        "has_more": True,
    }
    instance = GetSipLogMessagesResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
