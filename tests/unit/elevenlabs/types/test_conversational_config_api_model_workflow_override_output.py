from elevenlabs.types.conversational_config_api_model_workflow_override_output import (
    ConversationalConfigApiModelWorkflowOverrideOutput,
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
        "asr": {
            "quality": "high",
            "provider": "elevenlabs",
            "user_input_audio_format": "pcm_8000",
            "keywords": ["test-value"],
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
            "soft_timeout_config": {
                "timeout_seconds": 1,
                "message": "test-value",
                "additional_soft_timeout_messages": ["test-value"],
                "use_llm_generated_message": True,
                "randomize_fillers": True,
                "max_soft_timeouts_per_generation": 1,
                "pause_after_filler": True,
                "llm_generated_message_prompt_override": "test-value",
                "disable_until_first_user_message": True,
            },
            "noisy_environment_message": "test-value",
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
            "stability": 1,
            "speed": 1,
            "similarity_boost": 1,
            "clone_strength": 1,
            "gain_db": 1,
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
        "conversation": {
            "text_only": True,
            "max_duration_seconds": 1,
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
            "background_sound": {"volume": 1, "crossfade_loop": True},
            "source_attribution": True,
        },
        "language_presets": {
            "key": {
                "overrides": {},
                "first_message_translation": {
                    "source_hash": "test-value",
                    "text": "test-value",
                },
                "soft_timeout_translation": {
                    "source_hash": "test-value",
                    "text": "test-value",
                },
                "noisy_environment_message_translation": {
                    "source_hash": "test-value",
                    "text": "test-value",
                },
            }
        },
        "vad": {},
        "agent": {
            "first_message": "test-value",
            "language": "test-value",
            "hinglish_mode": True,
            "dynamic_variables": {"dynamic_variable_placeholders": {"key": {}}},
            "disable_first_message_interruptions": True,
            "max_conversation_duration_message": "test-value",
            "text_behavior_overrides": {"key": {}},
            "prompt": {
                "prompt": "test-value",
                "thinking_budget": 1,
                "enable_reasoning_summary": True,
                "temperature": 1,
                "max_tokens": 1,
                "tool_ids": ["test-value"],
                "tool_ids_strict": True,
                "enable_parallel_tool_calls": True,
                "mcp_server_ids": ["test-value"],
                "native_mcp_server_ids": ["test-value"],
                "ignore_default_personality": True,
                "timezone": "test-value",
                "cascade_timeout_seconds": 1,
            },
        },
    }
    instance = (
        ConversationalConfigApiModelWorkflowOverrideOutput.model_validate_original(wire)
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
