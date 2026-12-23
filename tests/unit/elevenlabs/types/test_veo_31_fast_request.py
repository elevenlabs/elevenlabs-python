from elevenlabs.types.veo_31_fast_request import Veo31FastRequest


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
        "negative_prompt": "test-value",
        "seed": 1,
        "enhance_prompt": True,
        "duration_secs": 4,
        "aspect_ratio": "16:9",
        "resolution": "720p",
        "generate_audio": True,
        "start_frame": {"type": "generation", "generation_id": "test-value"},
        "end_frame": {"type": "generation", "generation_id": "test-value"},
        "images": [
            {
                "image": {"type": "generation", "generation_id": "test-value"},
                "role": "subject",
            }
        ],
        "model_id": "veo-3.1-fast-generate-001",
    }
    instance = Veo31FastRequest.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
