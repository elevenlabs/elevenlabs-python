from elevenlabs.types.bytedance_seedream_5_pro_request import (
    BytedanceSeedream5ProRequest,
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
        "images": [{"type": "generation", "generation_id": "test-value"}],
        "aspect_ratio": "auto",
        "seed": 1,
        "model_id": "bytedance-seedream-5-pro",
        "resolution": "1K",
    }
    instance = BytedanceSeedream5ProRequest.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
