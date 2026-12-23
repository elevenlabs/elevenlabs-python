from elevenlabs.types.reception_service_update_response import (
    ReceptionServiceUpdateResponse,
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
        "service": {
            "pricing_mode": "fixed",
            "intake_questions": [
                {
                    "id": "test-value",
                    "label": "test-value",
                    "options": ["test-value"],
                    "required": True,
                    "is_active": True,
                }
            ],
            "groups": [{"label": "test-value", "rank": 0}],
            "ungrouped_rank": 0,
            "name": "test-value",
            "description": "test-value",
            "variants": [
                {
                    "id": "test-value",
                    "duration_minutes": 43200,
                    "price": 0,
                    "is_active": True,
                }
            ],
            "kind": "classic",
            "buffer_minutes": 0,
            "service_location": "business",
            "add_ons": [
                {
                    "id": "test-value",
                    "name": "test-value",
                    "description": "test-value",
                    "add_duration_minutes": 0,
                    "add_price": 0,
                }
            ],
            "max_participants": 2,
            "capacity": 1,
            "is_active": True,
            "any_staff_member": True,
            "staff_ids": ["test-value"],
            "asset_ids": ["test-value"],
            "advance_booking_minutes": 0,
            "location_ids": ["test-value"],
            "display_on_booking_page": True,
            "travel_minutes": 0,
            "travel_before": True,
            "travel_after": True,
            "promotions": [
                {
                    "id": "test-value",
                    "name": "test-value",
                    "variant_id": "test-value",
                    "add_on_id": "test-value",
                    "promotional_price": 0,
                    "days_of_week": [0],
                    "start_date": "test-value",
                    "end_date": "test-value",
                    "is_active": True,
                }
            ],
            "id": "test-value",
            "created_at_unix": 1,
            "updated_at_unix": 1,
            "duration_minutes": 1,
            "price": 1,
        },
        "has_affected_events": True,
    }
    instance = ReceptionServiceUpdateResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
