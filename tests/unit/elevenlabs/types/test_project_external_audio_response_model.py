from elevenlabs.types.project_external_audio_response_model import (
    ProjectExternalAudioResponseModel,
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
        "external_audio_id": "test-value",
        "filename": "test-value",
        "signed_url": "test-value",
        "offset_ms": 1,
        "duration_ms": 1,
        "start_time_ms": 1,
        "end_time_ms": 1,
        "order": "test-value",
        "track_id": "test-value",
        "created_at_ms": 1,
        "updated_at_ms": 1,
        "volume_gain_db": 1,
        "muted": True,
        "fade_in_ms": 1,
        "fade_out_ms": 1,
        "source_external_audio_id": "test-value",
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
        "error": "test-value",
        "current_snapshot_id": "test-value",
        "source_context": {
            "song_id": "test-value",
            "chat_id": "test-value",
            "title": "test-value",
            "description": "test-value",
            "genres": ["test-value"],
            "languages": ["test-value"],
            "is_explicit": True,
            "bpm": 1,
            "generation_settings": {"key": {}},
            "source_type": "song",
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
        "type": "audio",
        "import_speech_progress": 1,
    }
    instance = ProjectExternalAudioResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
