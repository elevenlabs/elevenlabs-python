from elevenlabs.types.body_speech_to_text_v_1_speech_to_text_post import (
    BodySpeechToTextV1SpeechToTextPost,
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
        "model_id": "test-value",
        "file": "test-value",
        "language_code": "test-value",
        "secondary_language_codes": ["test-value"],
        "numbers_format": "digits",
        "transcript_edit": "test-value",
        "tag_audio_events": True,
        "num_speakers": 1,
        "timestamps_granularity": "none",
        "diarize": True,
        "diarization_threshold": 0.1,
        "additional_formats": [
            {
                "include_speakers": True,
                "include_timestamps": True,
                "format": "segmented_json",
                "segment_on_silence_longer_than_s": 1,
                "max_segment_duration_s": 1,
                "max_segment_chars": 1,
            }
        ],
        "file_format": "pcm_s16le_16",
        "source_url": "test-value",
        "webhook": True,
        "webhook_id": "test-value",
        "temperature": 0,
        "seed": 0,
        "use_multi_channel": True,
        "multichannel_output_style": "separate",
        "webhook_metadata": "test-value",
        "entity_detection": "test-value",
        "no_verbatim": True,
        "use_speaker_library": True,
        "detect_speaker_roles": True,
        "infer_speaker_names": True,
        "entity_redaction": "test-value",
        "entity_redaction_mode": "test-value",
        "keyterms": ["test-value"],
    }
    instance = BodySpeechToTextV1SpeechToTextPost.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
