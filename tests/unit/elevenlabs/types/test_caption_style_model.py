from elevenlabs.types.caption_style_model import CaptionStyleModel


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
        "template": {
            "key": "test-value",
            "label": "test-value",
            "requires_high_fps": True,
        },
        "text_font": "test-value",
        "text_scale": 1,
        "text_color": "test-value",
        "text_align": "start",
        "text_style": "normal",
        "text_weight": "normal",
        "text_transform": "none",
        "text_blend_mode": "normal",
        "text_shadow": {
            "enabled": True,
            "color": "test-value",
            "opacity": 1,
            "blur": 1,
            "offset_x": 1,
            "offset_y": 1,
        },
        "text_outline": {
            "enabled": True,
            "color": "test-value",
            "opacity": 1,
            "width": 1,
        },
        "background_enabled": True,
        "background_color": "test-value",
        "background_opacity": 1,
        "background_blur": 1,
        "background_border_radius": 1,
        "word_highlights_enabled": True,
        "word_highlights_color": "test-value",
        "word_highlights_background_color": "test-value",
        "word_highlights_opacity": 1,
        "word_highlights_border_radius": 1,
        "word_highlights_blur": 1,
        "section_animation": {"enter_type": "none", "exit_type": "none"},
        "word_animation": {"enter_type": "none", "exit_type": "none"},
        "character_animation": {"enter_type": "none", "exit_type": "none"},
        "cursor_enabled": True,
        "width_pct": 1,
        "horizontal_placement": {"align": "left", "translate_pct": 1},
        "vertical_placement": {"align": "top", "translate_pct": 1},
        "auto_break_enabled": True,
        "max_lines_per_section": 1,
        "max_words_per_line": 1,
    }
    instance = CaptionStyleModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
