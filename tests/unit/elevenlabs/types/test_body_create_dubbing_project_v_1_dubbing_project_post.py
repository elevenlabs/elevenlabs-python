from elevenlabs.types.body_create_dubbing_project_v_1_dubbing_project_post import (
    BodyCreateDubbingProjectV1DubbingProjectPost,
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
        "file": "test-value",
        "source_url": "test-value",
        "reference": "test-value",
        "source_language": "test-value",
        "model_id": "dubbing_v1",
        "keyterms": ["test-value"],
        "webhook_ids": ["test-value"],
        "target_language": "test-value",
        "priority": 0,
        "transcript": "test-value",
    }
    instance = BodyCreateDubbingProjectV1DubbingProjectPost.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
