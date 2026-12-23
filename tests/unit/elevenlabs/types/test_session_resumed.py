from elevenlabs.types.session_resumed import SessionResumed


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
        "message_type": "session_resumed",
        "session_id": "test-value",
        "resume_token": "test-value",
        "audio_position_seconds": 1,
        "last_committed_transcript": {"segment_index": 1, "text": "test-value"},
        "config": {
            "sample_rate": 1,
            "num_channels": 1,
            "use_multi_channel": True,
            "audio_format": "pcm_8000",
            "language_code": "test-value",
            "secondary_languages": ["test-value"],
            "timestamps_granularity": "none",
            "vad_commit_strategy": True,
            "vad_silence_threshold_secs": 1,
            "end_of_turn_threshold": 1,
            "eager_end_of_turn_threshold": 1,
            "end_of_turn_silence_ms": 1,
            "vad_threshold": 1,
            "min_speech_duration_ms": 1,
            "min_silence_duration_ms": 1,
            "max_tokens_to_recompute": 1,
            "model_id": "scribe_v2_realtime",
            "disable_logging": True,
            "include_timestamps": True,
            "include_language_detection": True,
            "filter_background_audio": True,
            "keyterms": ["test-value"],
            "no_verbatim": True,
            "entity_detection": ["test-value"],
            "entity_redaction": ["test-value"],
            "entity_redaction_mode": "test-value",
            "keepalive_interval_ms": 1,
        },
    }
    instance = SessionResumed.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
