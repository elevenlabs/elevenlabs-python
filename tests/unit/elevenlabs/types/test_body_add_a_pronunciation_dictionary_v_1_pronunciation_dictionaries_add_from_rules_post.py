from elevenlabs.types.body_add_a_pronunciation_dictionary_v_1_pronunciation_dictionaries_add_from_rules_post import (
    BodyAddAPronunciationDictionaryV1PronunciationDictionariesAddFromRulesPost,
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
        "rules": [
            {
                "string_to_replace": "test-value",
                "case_sensitive": True,
                "word_boundaries": True,
                "type": "alias",
                "alias": "test-value",
            }
        ],
        "name": "test-value",
        "description": "test-value",
        "workspace_access": "admin",
    }
    instance = BodyAddAPronunciationDictionaryV1PronunciationDictionariesAddFromRulesPost.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
