from elevenlabs.types.reception_update_agent_info_request import (
    ReceptionUpdateAgentInfoRequest,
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
        "business_name": "test-value",
        "business_country": "test-value",
        "business_description": "test-value",
        "timezone": "test-value",
        "currency": "USD",
        "operating_hours": {
            "hours": {
                "key": [
                    {"start_hour": 0, "start_minute": 0, "end_hour": 0, "end_minute": 0}
                ]
            },
            "timezone": "test-value",
        },
        "tool_call_sound": "typing",
    }
    instance = ReceptionUpdateAgentInfoRequest.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
