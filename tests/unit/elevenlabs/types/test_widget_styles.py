from elevenlabs.types.widget_styles import WidgetStyles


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
        "base": "test-value",
        "base_hover": "test-value",
        "base_active": "test-value",
        "base_border": "test-value",
        "base_subtle": "test-value",
        "base_primary": "test-value",
        "base_error": "test-value",
        "accent": "test-value",
        "accent_hover": "test-value",
        "accent_active": "test-value",
        "accent_border": "test-value",
        "accent_subtle": "test-value",
        "accent_primary": "test-value",
        "launcher_base": "test-value",
        "launcher_base_hover": "test-value",
        "launcher_base_active": "test-value",
        "launcher_base_border": "test-value",
        "launcher_base_subtle": "test-value",
        "launcher_base_primary": "test-value",
        "launcher_accent": "test-value",
        "launcher_accent_hover": "test-value",
        "launcher_accent_active": "test-value",
        "launcher_accent_primary": "test-value",
        "overlay_padding": 1,
        "button_radius": 1,
        "input_radius": 1,
        "bubble_radius": 1,
        "sheet_radius": 1,
        "compact_sheet_radius": 1,
        "dropdown_sheet_radius": 1,
    }
    instance = WidgetStyles.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
