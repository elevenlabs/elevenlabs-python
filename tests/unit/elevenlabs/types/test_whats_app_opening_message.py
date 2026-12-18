from elevenlabs.types.whats_app_opening_message import WhatsAppOpeningMessage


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
    }
    instance = WhatsAppOpeningMessage.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
