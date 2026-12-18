from elevenlabs.types.reception_product import ReceptionProduct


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
        "pricing_mode": "fixed",
        "intake_questions": [
            {
                "id": "test-value",
                "label": "test-value",
                "kind": "text",
                "options": ["test-value"],
                "required": True,
                "is_active": True,
            }
        ],
        "groups": [{"label": "test-value", "rank": 0}],
        "ungrouped_rank": 0,
        "name": "test-value",
        "description": "test-value",
        "price": 0,
        "is_active": True,
        "orderable": True,
        "allowed_fulfillment_types": ["pickup"],
        "location_ids": ["test-value"],
        "stock": {"key": 0},
        "id": "test-value",
        "created_at_unix": 1,
        "updated_at_unix": 1,
    }
    instance = ReceptionProduct.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
