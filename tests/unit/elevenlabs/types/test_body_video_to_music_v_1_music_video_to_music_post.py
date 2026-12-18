from elevenlabs.types.body_video_to_music_v_1_music_video_to_music_post import (
    BodyVideoToMusicV1MusicVideoToMusicPost,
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
        "videos": ["test-value"],
        "description": "test-value",
        "tags": ["test-value"],
        "model_id": "music_v1",
        "add_sfx": True,
        "separate_tracks": True,
        "use_audio_as_reference": True,
        "finetune_id": "test-value",
        "finetune_strength": 1,
        "sign_with_c2pa": True,
    }
    instance = BodyVideoToMusicV1MusicVideoToMusicPost.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
