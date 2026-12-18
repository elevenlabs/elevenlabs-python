from elevenlabs.types.manual_verification_response import ManualVerificationResponse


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
        "extra_text": "test-value",
        "request_time_unix": 1,
        "files": [
            {
                "file_id": "test-value",
                "file_name": "test-value",
                "mime_type": "test-value",
                "size_bytes": 1,
                "upload_date_unix": 1,
            }
        ],
    }
    instance = ManualVerificationResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
