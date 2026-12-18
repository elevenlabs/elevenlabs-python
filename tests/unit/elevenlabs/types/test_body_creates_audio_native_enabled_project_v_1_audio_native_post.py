from elevenlabs.types.body_creates_audio_native_enabled_project_v_1_audio_native_post import (
    BodyCreatesAudioNativeEnabledProjectV1AudioNativePost,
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
        "name": "test-value",
        "image": "test-value",
        "author": "test-value",
        "title": "test-value",
        "small": True,
        "text_color": "test-value",
        "background_color": "test-value",
        "sessionization": 1,
        "voice_id": "test-value",
        "model_id": "test-value",
        "file": "test-value",
        "auto_convert": True,
        "apply_text_normalization": "auto",
        "pronunciation_dictionary_locators": ["test-value"],
    }
    instance = (
        BodyCreatesAudioNativeEnabledProjectV1AudioNativePost.model_validate_original(
            wire
        )
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
