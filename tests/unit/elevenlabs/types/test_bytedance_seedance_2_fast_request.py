from elevenlabs.types.bytedance_seedance_2_fast_request import (
    BytedanceSeedance2FastRequest,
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
        "webhook": {"type": "all"},
        "prompt": "test-value",
        "aspect_ratio": "auto",
        "duration_secs": 4,
        "seed": 1,
        "generate_audio": True,
        "start_frame": {"type": "generation", "generation_id": "test-value"},
        "end_frame": {"type": "generation", "generation_id": "test-value"},
        "images": [{"type": "generation", "generation_id": "test-value"}],
        "videos": [{"type": "generation", "generation_id": "test-value"}],
        "audios": [{"type": "generation", "generation_id": "test-value"}],
        "model_id": "bytedance-seedance-v2-fast",
        "resolution": "480p",
    }
    instance = BytedanceSeedance2FastRequest.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
