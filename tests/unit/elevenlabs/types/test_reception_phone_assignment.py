from elevenlabs.types.reception_phone_assignment import ReceptionPhoneAssignment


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
        "is_byo": True,
        "provider": "twilio",
        "nanp_area_code": 1,
        "customer_facing_agent_id": "test-value",
        "deactivated_at_unix": 1,
        "deactivation_reason": "tier_downgrade",
        "regulatory_status": "held",
        "regulatory_number_type": "local",
        "regulatory_country": "test-value",
        "id": "test-value",
        "created_at_unix": 1,
        "updated_at_unix": 1,
        "is_active": True,
        "accepts_public_calls": True,
    }
    instance = ReceptionPhoneAssignment.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
