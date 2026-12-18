from elevenlabs.types.body_text_to_dialogue_multi_voice_streaming_v_1_text_to_dialogue_stream_post import (
    BodyTextToDialogueMultiVoiceStreamingV1TextToDialogueStreamPost,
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
        "inputs": [{"text": "test-value", "voice_id": "test-value"}],
        "model_id": "test-value",
        "language_code": "test-value",
        "settings": {"stability": 0, "similarity": 0, "clone_strength": 0},
        "previous_text": "test-value",
        "future_text": "test-value",
        "pronunciation_dictionary_locators": [
            {"pronunciation_dictionary_id": "test-value", "version_id": "test-value"}
        ],
        "seed": 1,
        "apply_text_normalization": "auto",
        "use_pvc_as_ivc": True,
        "previous_request_ids": ["test-value"],
        "next_request_ids": ["test-value"],
        "audio_effects": {
            "filter_preset_id": "test-value",
            "distance": 0,
            "environment_id": "test-value",
            "background_noise_id": "test-value",
            "send_level": 0,
            "pan": -1,
        },
    }
    instance = BodyTextToDialogueMultiVoiceStreamingV1TextToDialogueStreamPost.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
