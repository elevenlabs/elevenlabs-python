from elevenlabs.types.gpt_image_25_sunburst_request import GptImage25SunburstRequest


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
        "mask": {"type": "generation", "generation_id": "test-value"},
        "quality": "low",
        "aspect_ratio": "auto",
        "resolution": "1K",
        "background": "transparent",
        "model_id": "gpt-image-2.5-sunburst",
    }
    instance = GptImage25SunburstRequest.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
