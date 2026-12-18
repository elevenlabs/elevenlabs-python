from elevenlabs.types.holiday_response_model import HolidayResponseModel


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
        "name": "test-value",
        "start_date": {"year": 2026, "month": 1, "day": 1},
        "end_date": {"year": 2026, "month": 1, "day": 1},
        "holiday_type": "closed",
        "override_hours": [
            {"start_hour": 0, "start_minute": 0, "end_hour": 0, "end_minute": 0}
        ],
        "time_off_type": "staff",
        "resource_id": "test-value",
        "location_id": "test-value",
        "reason": "test-value",
        "id": "test-value",
        "created_at_unix": 1,
        "updated_at_unix": 1,
    }
    instance = HolidayResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
