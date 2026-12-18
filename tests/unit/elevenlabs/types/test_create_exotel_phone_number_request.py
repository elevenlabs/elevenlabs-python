from elevenlabs.types.create_exotel_phone_number_request import (
    CreateExotelPhoneNumberRequest,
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
        "provider": "exotel",
        "agent_id": "test-value",
        "account_sid": "test-value",
        "api_key": "test-value",
        "api_token": "test-value",
        "api_subdomain": "api.in.exotel.com",
        "app_id": "test-value",
        "applet_url": "test-value",
    }
    instance = CreateExotelPhoneNumberRequest.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
