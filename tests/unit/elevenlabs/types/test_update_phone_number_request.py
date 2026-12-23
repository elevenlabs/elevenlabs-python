from elevenlabs.types.update_phone_number_request import UpdatePhoneNumberRequest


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
        "agent_id": "test-value",
        "label": "test-value",
        "inbound_trunk_config": {
            "allowed_addresses": ["test-value"],
            "allowed_numbers": ["test-value"],
            "media_encryption": "disabled",
            "credentials": {"username": "test-value", "password": "test-value"},
            "remote_domains": ["test-value"],
            "attributes_to_headers": {"key": "test-value"},
            "wait_for_ack": True,
        },
        "outbound_trunk_config": {
            "address": "test-value",
            "transport": "auto",
            "media_encryption": "disabled",
            "headers": {"key": "test-value"},
            "attributes_to_headers": {"key": "test-value"},
            "credentials": {"username": "test-value", "password": "test-value"},
            "enabled_codecs": ["G722/8000"],
        },
        "livekit_stack": "standard",
        "store_sip_messages": True,
        "environment": "test-value",
        "branch_id": "test-value",
    }
    instance = UpdatePhoneNumberRequest.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
