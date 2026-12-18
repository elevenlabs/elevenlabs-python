from elevenlabs.types.speech_engine_response import SpeechEngineResponse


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
        "speech_engine_id": "test-value",
        "name": "test-value",
        "speech_engine": {
            "ws_url": "test-value",
            "request_headers": {"key": "test-value"},
        },
        "asr": {
            "quality": "high",
            "provider": "elevenlabs",
            "user_input_audio_format": "pcm_8000",
            "keywords": ["test-value"],
        },
        "tts": {
            "model_id": "eleven_turbo_v2",
            "voice_id": "test-value",
            "supported_voices": [
                {
                    "label": "test-value",
                    "voice_id": "test-value",
                    "description": "test-value",
                    "language": "test-value",
                    "stability": 0,
                    "speed": 0.7,
                    "similarity_boost": 0,
                    "clone_strength": 0,
                    "gain_db": -12,
                }
            ],
            "expressive_mode": True,
            "suggested_audio_tags": [
                {"tag": "test-value", "description": "test-value"}
            ],
            "agent_output_audio_format": "pcm_8000",
            "optimize_streaming_latency": 0,
            "stability": 0,
            "speed": 0.7,
            "similarity_boost": 0,
            "clone_strength": 0,
            "gain_db": -12,
            "text_normalisation_type": "system_prompt",
            "pronunciation_dictionary_locators": [
                {
                    "pronunciation_dictionary_id": "test-value",
                    "version_id": "test-value",
                }
            ],
            "enable_phoneme_tags": True,
            "audio_effects": {
                "filter_preset_id": "test-value",
                "distance": 0,
                "environment_id": "test-value",
                "background_noise_id": "test-value",
                "send_level": 0,
                "pan": -1,
            },
        },
        "turn": {
            "turn_timeout": 1,
            "initial_wait_time": 1,
            "silence_end_call_timeout": 1,
            "turn_eagerness": "patient",
            "spelling_patience": "auto",
            "speculative_turn": True,
            "retranscribe_on_turn_timeout": True,
            "turn_model": "turn_v2",
            "interruption_ignore_terms": ["test-value"],
            "interruption_ignore_term_languages": ["test-value"],
            "merge_with_default_ignore_terms": True,
            "transcribe_on_disabled_interruptions": True,
        },
        "vad": {},
        "conversation": {
            "text_only": True,
            "max_duration_seconds": 1,
            "max_duration_warning_seconds": 1,
            "client_events": ["conversation_initiation_metadata"],
            "file_input": {
                "enabled": True,
                "max_files_in_memory": 1,
                "max_files_per_conversation": 1,
            },
            "monitoring_enabled": True,
            "monitoring_events": ["conversation_initiation_metadata"],
            "dtmf_input_settings": {
                "dtmf_input_timeout": 0.5,
                "hash_terminator": True,
                "redact_input": True,
            },
            "background_sound": {"volume": 0.01, "crossfade_loop": True},
            "source_attribution": True,
        },
        "privacy": {
            "record_voice": True,
            "retention_days": 1,
            "delete_transcript_and_pii": True,
            "delete_audio": True,
            "apply_to_existing_conversations": True,
            "zero_retention_mode": True,
            "conversation_history_redaction": {
                "enabled": True,
                "excluded_data_collection_ids": ["test-value"],
            },
            "user_memory": {"enabled": True},
        },
        "call_limits": {
            "agent_concurrency_limit": 1,
            "daily_limit": 1,
            "bursting_enabled": True,
        },
        "auth": {"enable_auth": True},
        "upstream_auth": {
            "issuer": "test-value",
            "keys": [{"kid": "test-value", "pub": "test-value"}],
        },
        "language": "test-value",
        "cascade_timeout_seconds": 1,
        "tags": ["test-value"],
        "overrides": {"first_message": True},
        "metadata": {
            "created_at_unix_secs": 1,
            "updated_at_unix_secs": 1,
            "created_from": "cli",
            "last_updated_from": "cli",
        },
        "access_info": {
            "is_creator": True,
            "creator_name": "test-value",
            "creator_email": "test-value",
            "role": "admin",
            "anonymous_access_level_override": "admin",
            "access_source": "creator",
        },
    }
    instance = SpeechEngineResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
