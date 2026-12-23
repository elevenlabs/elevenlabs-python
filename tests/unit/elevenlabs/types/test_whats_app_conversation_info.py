from elevenlabs.types.whats_app_conversation_info import WhatsAppConversationInfo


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
        "direction": "inbound",
        "whatsapp_phone_number_id": "test-value",
        "whatsapp_user_id": "test-value",
        "awaiting_first_user_message": True,
        "recipient": {"phone": "test-value", "bsuid": "test-value"},
        "call_permission_request": {
            "state": "blocked",
            "requested_at_unix": 1,
            "responded_at_unix": 1,
            "permanent": True,
            "granted_by_user_call": True,
        },
        "call_result": "answered",
        "opening_message": {
            "template_name": "test-value",
            "wamid": "test-value",
            "sent_at_unix": 1,
            "delivered_at_unix": 1,
            "read_at_unix": 1,
            "replied_at_unix": 1,
            "failed_at_unix": 1,
            "error_code": "test-value",
            "pricing_category": "test-value",
            "billable": True,
        },
        "customer_phone_number": "test-value",
    }
    instance = WhatsAppConversationInfo.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
