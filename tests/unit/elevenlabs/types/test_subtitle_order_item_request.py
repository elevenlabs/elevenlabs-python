from elevenlabs.types.subtitle_order_item_request import SubtitleOrderItemRequest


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
        "kind": "subtitles",
        "media_ids": ["test-value"],
        "source_language": "test-value",
        "destination_languages": ["test-value"],
        "cue_options": {
            "min_duration_ms": 2000,
            "max_duration_ms": 4000,
            "max_lines_per_cue": 1,
            "max_chars_per_line": 16,
            "max_chars_per_s": 15,
            "min_gap_between_cues_frames": 0,
        },
        "sdh": True,
        "instructions": "test-value",
    }
    instance = SubtitleOrderItemRequest.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
