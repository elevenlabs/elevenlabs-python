from elevenlabs.types.get_phone_number_sip_trunk_response_model import (
    GetPhoneNumberSipTrunkResponseModel,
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
        "phone_number": "test-value",
        "label": "test-value",
        "supports_inbound": True,
        "supports_outbound": True,
        "phone_number_id": "test-value",
        "assigned_agent": {
            "agent_id": "test-value",
            "agent_name": "test-value",
            "environment": "test-value",
            "branch_id": "test-value",
        },
        "provider": "sip_trunk",
        "provider_config": {
            "address": "test-value",
            "transport": "auto",
            "media_encryption": "disabled",
            "headers": {"key": "test-value"},
            "attributes_to_headers": {"key": "test-value"},
            "has_auth_credentials": True,
            "username": "test-value",
            "has_outbound_trunk": True,
            "enabled_codecs": ["G722/8000"],
        },
        "outbound_trunk": {
            "address": "test-value",
            "transport": "auto",
            "media_encryption": "disabled",
            "headers": {"key": "test-value"},
            "attributes_to_headers": {"key": "test-value"},
            "has_auth_credentials": True,
            "username": "test-value",
            "has_outbound_trunk": True,
            "enabled_codecs": ["G722/8000"],
        },
        "inbound_trunk": {
            "allowed_addresses": ["test-value"],
            "allowed_numbers": ["test-value"],
            "media_encryption": "disabled",
            "has_auth_credentials": True,
            "username": "test-value",
            "remote_domains": ["test-value"],
            "attributes_to_headers": {"key": "test-value"},
            "wait_for_ack": True,
        },
        "livekit_stack": "standard",
        "store_sip_messages": True,
    }
    instance = GetPhoneNumberSipTrunkResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
