from elevenlabs.types.body_update_pvc_voice_sample_v_1_voices_pvc_voice_id_samples_sample_id_post import (
    BodyUpdatePvcVoiceSampleV1VoicesPvcVoiceIdSamplesSampleIdPost,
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
        "remove_background_noise": True,
        "selected_speaker_ids": ["test-value"],
        "trim_start_time": 1,
        "trim_end_time": 1,
        "file_name": "test-value",
    }
    instance = BodyUpdatePvcVoiceSampleV1VoicesPvcVoiceIdSamplesSampleIdPost.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
