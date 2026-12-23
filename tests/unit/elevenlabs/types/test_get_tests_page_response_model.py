from elevenlabs.types.get_tests_page_response_model import GetTestsPageResponseModel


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
        "tests": [
            {
                "id": "test-value",
                "name": "test-value",
                "access_info": {
                    "is_creator": True,
                    "creator_name": "test-value",
                    "creator_email": "test-value",
                    "role": "admin",
                },
                "created_at_unix_secs": 1,
                "last_updated_at_unix_secs": 1,
                "type": "llm",
                "entity_type": "test",
                "folder_parent_id": "test-value",
                "folder_path": [{"id": "test-value", "name": "test-value"}],
                "children_count": 1,
                "conversation_initiation_source": "unknown",
            }
        ],
        "next_cursor": "test-value",
        "has_more": True,
    }
    instance = GetTestsPageResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
