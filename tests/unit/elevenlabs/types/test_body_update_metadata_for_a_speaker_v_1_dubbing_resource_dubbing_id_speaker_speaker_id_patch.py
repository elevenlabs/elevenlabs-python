from elevenlabs.types.body_update_metadata_for_a_speaker_v_1_dubbing_resource_dubbing_id_speaker_speaker_id_patch import (
    BodyUpdateMetadataForASpeakerV1DubbingResourceDubbingIdSpeakerSpeakerIdPatch,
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
        "speaker_name": "test-value",
        "voice_id": "test-value",
        "voice_stability": 1,
        "voice_similarity": 1,
        "voice_style": 1,
        "languages": ["test-value"],
    }
    instance = BodyUpdateMetadataForASpeakerV1DubbingResourceDubbingIdSpeakerSpeakerIdPatch.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
