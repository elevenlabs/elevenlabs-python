from elevenlabs.types.reception_staff_resource import ReceptionStaffResource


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
        "groups": [{"label": "test-value", "rank": 0}],
        "ungrouped_rank": 0,
        "name": "test-value",
        "description": "test-value",
        "is_active": True,
        "email": "test-value",
        "phone": "test-value",
        "sms_notifications_opted_in": True,
        "photo_url": "test-value",
        "location_id": "test-value",
        "working_hours": {
            "hours": {
                "key": [
                    {"start_hour": 0, "start_minute": 0, "end_hour": 0, "end_minute": 0}
                ]
            },
            "timezone": "test-value",
        },
        "display_on_booking_page": True,
        "customer_facing_name": "test-value",
        "id": "test-value",
        "created_at_unix": 1,
        "updated_at_unix": 1,
    }
    instance = ReceptionStaffResource.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
