from elevenlabs.types.body_create_a_new_voice_from_voice_preview_v_1_text_to_voice_post import (
    BodyCreateANewVoiceFromVoicePreviewV1TextToVoicePost,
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
        "voice_name": "test-value",
        "voice_description": "test-valuexxxxxxxxxx",
        "generated_voice_id": "test-value",
        "labels": {"key": "test-value"},
        "played_not_selected_voice_ids": ["test-value"],
    }
    instance = (
        BodyCreateANewVoiceFromVoicePreviewV1TextToVoicePost.model_validate_original(
            wire
        )
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
