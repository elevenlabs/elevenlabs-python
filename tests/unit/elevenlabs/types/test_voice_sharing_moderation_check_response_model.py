from elevenlabs.types.voice_sharing_moderation_check_response_model import (
    VoiceSharingModerationCheckResponseModel,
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
        "date_checked_unix": 1,
        "name_value": "test-value",
        "name_check": True,
        "description_value": "test-value",
        "description_check": True,
        "sample_ids": ["test-value"],
        "sample_checks": [1],
        "captcha_ids": ["test-value"],
        "captcha_checks": [1],
    }
    instance = VoiceSharingModerationCheckResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
