from elevenlabs.types.template_run_list_response import TemplateRunListResponse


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
        "runs": [
            {
                "id": "test-value",
                "template_id": "test-value",
                "version_id": "test-value",
                "status": "pending",
                "outputs": {
                    "key": {
                        "id": "test-value",
                        "status": "pending",
                        "error_message": "test-value",
                        "content_url": "test-value",
                        "content_mime_type": "test-value",
                        "type": "image",
                    }
                },
            }
        ],
        "next_cursor": "test-value",
        "has_more": True,
    }
    instance = TemplateRunListResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
