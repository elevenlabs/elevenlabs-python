from elevenlabs.types.bulk_operation_response import BulkOperationResponse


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
        "batch_id": "test-value",
        "operation": "test-value",
        "status": "pending",
        "error": {"code": "test-value", "message": "test-value"},
        "counts": {"total": 1, "succeeded": 1, "failed": 1, "pending": 1},
        "created_at_unix": 1,
        "updated_at_unix": 1,
        "completed_at_unix": 1,
        "rows": [
            {
                "row": 1,
                "status": "pending",
                "workspace_id": "test-value",
                "error": {"code": "test-value", "message": "test-value"},
                "result": {"key": {}},
            }
        ],
    }
    instance = BulkOperationResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
