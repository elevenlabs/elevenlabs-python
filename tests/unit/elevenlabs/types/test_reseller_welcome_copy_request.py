from elevenlabs.types.reseller_welcome_copy_request import ResellerWelcomeCopyRequest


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
        "details_table": [
            {
                "label": [{"value": "test-value", "type": "text"}],
                "value": [{"value": "test-value", "type": "text"}],
            }
        ],
        "subject": [{"value": "test-value", "type": "text"}],
        "heading": [{"value": "test-value", "type": "text"}],
        "greeting": [{"value": "test-value", "type": "text"}],
        "intro": [{"value": "test-value", "type": "text"}],
        "body": [{"value": "test-value", "type": "text"}],
        "cta_label": [{"value": "test-value", "type": "text"}],
        "closing": [{"value": "test-value", "type": "text"}],
    }
    instance = ResellerWelcomeCopyRequest.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
