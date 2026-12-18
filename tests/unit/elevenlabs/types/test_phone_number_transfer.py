from elevenlabs.types.phone_number_transfer import PhoneNumberTransfer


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
        "custom_sip_headers": [
            {"key": "test-value", "value": "test-value", "type": "static"}
        ],
        "transfer_destination": {"phone_number": "test-value", "type": "phone"},
        "transfer_type": "blind",
        "sip_refer_play_dialtone": True,
        "uui": {
            "data": "test-value",
            "protocol_discriminator": "test-value",
            "protocol_discriminator_mode": "prefix",
        },
        "post_dial_digits": {"value": "test-value", "type": "static"},
        "phone_number": "test-value",
        "condition": "test-value",
    }
    instance = PhoneNumberTransfer.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
