from elevenlabs.types.get_pronunciation_dictionaries_metadata_response_model import (
    GetPronunciationDictionariesMetadataResponseModel,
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
        "pronunciation_dictionaries": [
            {
                "id": "test-value",
                "latest_version_id": "test-value",
                "latest_version_rules_num": 1,
                "name": "test-value",
                "permission_on_resource": "admin",
                "created_by": "test-value",
                "creation_time_unix": 1,
                "archived_time_unix": 1,
                "description": "test-value",
            }
        ],
        "next_cursor": "test-value",
        "has_more": True,
    }
    instance = (
        GetPronunciationDictionariesMetadataResponseModel.model_validate_original(wire)
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
