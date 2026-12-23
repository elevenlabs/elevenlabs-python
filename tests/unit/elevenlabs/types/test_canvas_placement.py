from elevenlabs.types.canvas_placement import CanvasPlacement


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
        "x_relative": 1,
        "y_relative": 1,
        "scale_x": 1,
        "scale_y": 1,
        "pivot_x": 1,
        "pivot_y": 1,
        "skew_x": 1,
        "skew_y": 1,
        "crop_top": 1,
        "crop_right": 1,
        "crop_bottom": 1,
        "crop_left": 1,
        "flip_x": True,
        "flip_y": True,
    }
    instance = CanvasPlacement.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
