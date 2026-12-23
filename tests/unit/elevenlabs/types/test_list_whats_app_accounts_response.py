from elevenlabs.types.list_whats_app_accounts_response import (
    ListWhatsAppAccountsResponse,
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
        "items": [
            {
                "business_account_id": "test-value",
                "phone_number_id": "test-value",
                "business_account_name": "test-value",
                "phone_number_name": "test-value",
                "phone_number": "test-value",
                "account_type": "cloud_api",
                "assigned_agent_id": "test-value",
                "enable_messaging": True,
                "enable_audio_message_response": True,
                "enable_typing_indicator": True,
                "assigned_agent_name": "test-value",
                "is_token_expired": True,
            }
        ]
    }
    instance = ListWhatsAppAccountsResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
