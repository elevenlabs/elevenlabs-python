from elevenlabs.types.pronunciation_dictionary_phoneme_rule_response_model import (
    PronunciationDictionaryPhonemeRuleResponseModel,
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
        "string_to_replace": "test-value",
        "case_sensitive": True,
        "word_boundaries": True,
        "type": "phoneme",
        "phoneme": "test-value",
        "alphabet": "test-value",
    }
    instance = PronunciationDictionaryPhonemeRuleResponseModel.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
