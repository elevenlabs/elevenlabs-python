from elevenlabs.types.template_list_response import TemplateListResponse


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
        "templates": [
            {
                "id": "test-value",
                "name": "test-value",
                "description": "test-value",
                "versions": [
                    {
                        "version_id": "test-value",
                        "published_at_unix": 1,
                        "is_latest": True,
                        "inputs": [
                            {
                                "id": "test-value",
                                "content_schema": {
                                    "title": "test-value",
                                    "description": "test-value",
                                    "enum": ["test-value"],
                                    "type": "string",
                                },
                            }
                        ],
                        "outputs": [
                            {
                                "id": "test-value",
                                "content_schema": {
                                    "title": "test-value",
                                    "description": "test-value",
                                    "enum": ["test-value"],
                                    "type": "string",
                                },
                            }
                        ],
                    }
                ],
                "has_more_versions": True,
            }
        ],
        "next_cursor": "test-value",
        "has_more": True,
    }
    instance = TemplateListResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
