from elevenlabs.types.pronunciation_dictionary_version_response_model import (
    PronunciationDictionaryVersionResponseModel,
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
        "version_id": "test-value",
        "version_rules_num": 1,
        "pronunciation_dictionary_id": "test-value",
        "dictionary_name": "test-value",
        "version_name": "test-value",
        "permission_on_resource": "admin",
        "created_by": "test-value",
        "creation_time_unix": 1,
        "archived_time_unix": 1,
    }
    instance = PronunciationDictionaryVersionResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
