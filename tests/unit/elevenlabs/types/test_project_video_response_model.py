from elevenlabs.types.project_video_response_model import ProjectVideoResponseModel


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
        "video_id": "test-value",
        "filename": "test-value",
        "signed_url": "test-value",
        "signed_preview_url": "test-value",
        "offset_ms": 1,
        "duration_ms": 1,
        "volume_gain_db": 1,
        "muted": True,
        "fade_in_ms": 1,
        "fade_out_ms": 1,
        "width": 1,
        "height": 1,
        "codec": "test-value",
        "order": "test-value",
        "created_at_ms": 1,
        "updated_at_ms": 1,
        "error": "test-value",
        "thumbnail_interval_seconds": 1,
        "thumbnail_size": [1, 1],
        "thumbnail_sheets": [
            {
                "start_thumbnail_index": 1,
                "thumbnail_count": 1,
                "signed_cloud_url": "test-value",
            }
        ],
        "start_time_ms": 1,
        "end_time_ms": 1,
        "asset_preview_signed_url": "test-value",
        "source_video_id": "test-value",
        "source_asset_id": "test-value",
        "source_platform_asset_id": "test-value",
        "pending_blocks_metadata": {
            "target_global_offset_ms": 1,
            "block_ids": ["test-value"],
        },
        "pending_external_audios_metadata": {
            "target_global_offset_ms": 1,
            "external_audio_ids": ["test-value"],
        },
        "speech_imported": True,
        "pending_task": {
            "type": "preprocessing",
            "progress": 1,
            "started_at_ms": 1,
            "updated_at_ms": 1,
            "metadata": {"key": {}},
        },
        "audio_track_ready": True,
        "export_format_ready": True,
        "current_snapshot_id": "test-value",
        "source_context": {
            "source_type": "generation",
            "generation_id": "test-value",
            "prompt": "test-value",
            "model_id": "test-value",
            "model_provider": "test-value",
            "generation_session_id": "test-value",
            "session_iteration_id": "test-value",
            "model_parameters": {"key": {}},
            "extend_video": {
                "generation_id": "test-value",
                "content_asset_id": "test-value",
                "template_node_id": "test-value",
            },
        },
        "analysis": {
            "status": "processing",
            "data": {
                "title": "test-value",
                "description": "test-value",
                "content_type": "test-value",
                "overall_pacing": "test-value",
            },
            "updated_at_ms": 1,
        },
        "transcription": {
            "status": "processing",
            "data": {
                "language_code": "test-value",
                "text": "test-value",
                "words": ["test-value"],
                "word_start_times_ms": [1],
                "word_end_times_ms": [1],
                "word_speaker_ids": ["test-value"],
            },
            "updated_at_ms": 1,
        },
        "type": "video",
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
        "playback_speed": 1,
        "opacity": 0,
        "track_id": "test-value",
        "preview_job_progress": 1,
        "import_speech_progress": 1,
    }
    instance = ProjectVideoResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
