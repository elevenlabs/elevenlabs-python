from elevenlabs.types.body_text_to_speech_stream_with_timestamps import (
    BodyTextToSpeechStreamWithTimestamps,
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
        "text": "test-value",
        "model_id": "test-value",
        "language_code": "test-value",
        "voice_settings": {
            "stability": 0,
            "use_speaker_boost": True,
            "similarity_boost": 0,
            "style": 1,
            "speed": 1,
            "clone_strength": 0,
        },
        "pronunciation_dictionary_locators": [
            {"pronunciation_dictionary_id": "test-value", "version_id": "test-value"}
        ],
        "seed": 1,
        "previous_text": "test-value",
        "next_text": "test-value",
        "previous_request_ids": ["test-value"],
        "next_request_ids": ["test-value"],
        "use_pvc_as_ivc": True,
        "apply_text_normalization": "auto",
        "apply_language_text_normalization": True,
        "audio_effects": {
            "filter_preset_id": "test-value",
            "distance": 0,
            "environment_id": "test-value",
            "background_noise_id": "test-value",
            "send_level": 0,
            "pan": -1,
        },
    }
    instance = BodyTextToSpeechStreamWithTimestamps.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
