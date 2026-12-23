from elevenlabs.types.lipsync_response import LipsyncResponse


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
        "lipsync_id": "test-value",
        "status": "preparing",
        "model_id": "test-value",
        "reference": "test-value",
        "duration_s": 1,
        "outputs": {"synced_video": "test-value"},
        "error": {"code": "test-value", "message": "test-value", "retryable": True},
        "created_at": "test-value",
        "completed_at": "test-value",
        "expires_at": "test-value",
    }
    instance = LipsyncResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
