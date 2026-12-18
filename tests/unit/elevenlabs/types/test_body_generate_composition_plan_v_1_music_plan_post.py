from elevenlabs.types.body_generate_composition_plan_v_1_music_plan_post import (
    BodyGenerateCompositionPlanV1MusicPlanPost,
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
        "prompt": "test-value",
        "music_length_ms": 3000,
        "source_composition_plan": {
            "positive_global_styles": ["test-value"],
            "negative_global_styles": ["test-value"],
            "sections": [
                {
                    "section_name": "test-value",
                    "positive_local_styles": ["test-value"],
                    "negative_local_styles": ["test-value"],
                    "duration_ms": 3000,
                    "lines": ["test-value"],
                }
            ],
        },
        "model_id": "music_v1",
    }
    instance = BodyGenerateCompositionPlanV1MusicPlanPost.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
