from elevenlabs.types.workflow_phone_number_node_model_output import (
    WorkflowPhoneNumberNodeModelOutput,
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
        "type": "phone_number",
        "label": "test-value",
        "position": {"x": 1, "y": 1},
        "edge_order": ["test-value"],
        "provider_configs": [
            {
                "type": "twilio",
                "config": {
                    "transfer_destination": {
                        "destination": "test-value",
                        "type": "phone",
                    },
                    "post_dial_digits": {"value": "test-value", "type": "static"},
                    "type": "twilio_warm_conference_transfer",
                },
            }
        ],
    }
    instance = WorkflowPhoneNumberNodeModelOutput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
