from elevenlabs.types.permitted_transfer_to_number_tool_config import (
    PermittedTransferToNumberToolConfig,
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
        "system_tool_type": "transfer_to_number",
        "transfers": [
            {
                "custom_sip_headers": [
                    {"key": "test-value", "value": "test-value", "type": "static"}
                ],
                "transfer_destination": {"phone_number": "test-value", "type": "phone"},
                "transfer_type": "blind",
                "sip_refer_play_dialtone": True,
                "uui": {"data": "test-value", "protocol_discriminator": "test-value"},
                "post_dial_digits": {"value": "test-value", "type": "static"},
                "phone_number": "test-value",
                "condition": "test-value",
            }
        ],
        "transfer_rules": [
            {
                "provider_configs": [
                    {
                        "type": "twilio",
                        "config": {
                            "transfer_destination": {
                                "destination": "test-value",
                                "type": "phone",
                            },
                            "post_dial_digits": {
                                "value": "test-value",
                                "type": "static",
                            },
                            "type": "twilio_warm_conference_transfer",
                        },
                    }
                ],
                "condition": "test-value",
            }
        ],
        "enable_client_message": True,
    }
    instance = PermittedTransferToNumberToolConfig.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
