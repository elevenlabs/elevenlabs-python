from elevenlabs.types.bytedance_seedance_25_request import BytedanceSeedance25Request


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
        "model_id": "bytedance-seedance-v2.5",
        "prompt": "test-value",
        "aspect_ratio": "auto",
        "resolution": "480p",
        "duration_secs": 4,
        "generate_audio": True,
        "start_frame": {"type": "generation", "generation_id": "test-value"},
        "end_frame": {"type": "generation", "generation_id": "test-value"},
        "images": [{"type": "generation", "generation_id": "test-value"}],
        "videos": [{"type": "generation", "generation_id": "test-value"}],
        "audios": [{"type": "generation", "generation_id": "test-value"}],
    }
    instance = BytedanceSeedance25Request.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
