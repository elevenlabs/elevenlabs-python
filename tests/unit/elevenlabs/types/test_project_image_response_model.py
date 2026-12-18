from elevenlabs.types.project_image_response_model import ProjectImageResponseModel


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
        "image_id": "test-value",
        "filename": "test-value",
        "signed_url": "test-value",
        "thumbnail_signed_url": "test-value",
        "type": "image",
        "source": "upload",
        "file_size_bytes": 1,
        "width": 1,
        "height": 1,
        "track_id": "test-value",
        "offset_ms": 1,
        "duration_ms": 1,
        "order": "test-value",
        "canvas_placement": {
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
        },
        "animation": {
            "enter_effect": "none",
            "enter_duration_ms": 1,
            "exit_effect": "none",
            "exit_duration_ms": 1,
        },
        "opacity": 0,
        "created_at_ms": 1,
        "updated_at_ms": 1,
        "current_snapshot_id": "test-value",
        "source_asset_id": "test-value",
        "source_platform_asset_id": "test-value",
        "error": "test-value",
        "pending_task": {
            "type": "preprocessing",
            "progress": 1,
            "started_at_ms": 1,
            "updated_at_ms": 1,
            "metadata": {"key": {}},
        },
        "analysis": {
            "status": "processing",
            "data": {
                "title": "test-value",
                "description": "test-value",
                "content_type": "test-value",
                "mood_and_style": "test-value",
                "composition_notes": "test-value",
                "visible_text": "test-value",
            },
            "updated_at_ms": 1,
        },
    }
    instance = ProjectImageResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
