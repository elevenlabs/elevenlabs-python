from elevenlabs.types.update_agent_request import UpdateAgentRequest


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
        "conversation_config": {
            "asr": {"keywords": ["test-value"]},
            "turn": {
                "turn_timeout": 1,
                "initial_wait_time": 1,
                "silence_end_call_timeout": 1,
                "speculative_turn": True,
                "retranscribe_on_turn_timeout": True,
                "interruption_ignore_terms": ["test-value"],
                "interruption_ignore_term_languages": ["test-value"],
                "merge_with_default_ignore_terms": True,
                "transcribe_on_disabled_interruptions": True,
                "noisy_environment_detection": True,
                "noisy_environment_message": "test-value",
            },
            "tts": {
                "voice_id": "test-value",
                "expressive_mode": True,
                "stability": 0,
                "speed": 0.7,
                "similarity_boost": 0,
                "clone_strength": 0,
                "gain_db": -12,
                "enable_phoneme_tags": True,
            },
            "conversation": {
                "text_only": True,
                "max_duration_seconds": 1,
                "max_duration_warning_seconds": 1,
                "monitoring_enabled": True,
                "source_attribution": True,
            },
            "language_presets": {"key": {"overrides": {}}},
            "vad": {},
            "agent": {
                "first_message": "test-value",
                "language": "test-value",
                "hinglish_mode": True,
                "dynamic_variables": {},
                "disable_first_message_interruptions": True,
                "max_conversation_duration_message": "test-value",
            },
        },
        "platform_settings": {
            "evaluation": {},
            "widget": {
                "bg_color": "test-value",
                "text_color": "test-value",
                "btn_color": "test-value",
                "btn_text_color": "test-value",
                "border_color": "test-value",
                "focus_color": "test-value",
                "border_radius": 1,
                "btn_radius": 1,
                "action_text": "test-value",
                "start_call_text": "test-value",
                "end_call_text": "test-value",
                "expand_text": "test-value",
                "listening_text": "test-value",
                "speaking_text": "test-value",
                "shareable_page_text": "test-value",
                "shareable_page_show_terms": True,
                "terms_text": "test-value",
                "terms_html": "test-value",
                "terms_key": "test-value",
                "show_avatar_when_collapsed": True,
                "disable_banner": True,
                "override_link": "test-value",
                "markdown_link_include_www": True,
                "markdown_link_allow_http": True,
                "mic_muting_enabled": True,
                "transcript_enabled": True,
                "text_input_enabled": True,
                "conversation_mode_toggle_enabled": True,
                "default_expanded": True,
                "always_expanded": True,
                "dismissible": True,
                "show_agent_status": True,
                "show_conversation_id": True,
                "strip_audio_tags": True,
                "show_resize_button": True,
                "end_confirmation_enabled": True,
                "mobile_fullscreen": True,
                "transcript_speech_sync_enabled": True,
                "language_selector": True,
                "supports_text_only": True,
                "custom_avatar_path": "test-value",
            },
            "data_collection": {
                "key": {
                    "type": "boolean",
                    "description": "test-value",
                    "enum": ["test-value"],
                    "is_system_provided": True,
                    "dynamic_variable": "test-value",
                    "allowed_values_dynamic_variable": "test-value",
                    "is_omitted": True,
                    "name": "test-value",
                }
            },
            "data_collection_scopes": {"key": "conversation"},
            "analysis_items": {},
            "overrides": {
                "custom_llm_extra_body": True,
                "enable_conversation_initiation_client_data_from_webhook": True,
                "enable_starting_workflow_node_id_from_client": True,
                "enable_procedure_ids_from_client": True,
            },
            "workspace_overrides": {},
            "testing": {},
            "archived": True,
            "guardrails": {},
            "summary_language": "test-value",
            "auto_translate_transcript_to_app_language": True,
            "auth": {
                "enable_auth": True,
                "require_origin_header": True,
                "shareable_token": "test-value",
            },
            "call_limits": {
                "agent_concurrency_limit": 1,
                "daily_limit": 1,
                "bursting_enabled": True,
            },
            "queueing_config": {"enabled": True, "wait_timeout_seconds": 1800},
            "privacy": {
                "record_voice": True,
                "retention_days": 1,
                "delete_transcript_and_pii": True,
                "delete_audio": True,
                "apply_to_existing_conversations": True,
                "zero_retention_mode": True,
            },
            "trust_context": "unknown",
            "analysis_llm": "gpt-4o-mini",
            "topic_discovery": {},
            "sentiment_analysis": {},
            "alerting": {
                "auto_resolve_after_inactive_minutes": 1,
                "environments": ["test-value"],
            },
        },
        "workflow": {
            "edges": {"key": {"source": "test-value", "target": "test-value"}},
            "nodes": {
                "key": {
                    "label": "test-value",
                    "edge_order": ["test-value"],
                    "type": "start",
                }
            },
            "prevent_subagent_loops": True,
        },
        "name": "test-value",
        "tags": ["test-value"],
        "version_description": "test-value",
        "procedures": {
            "key": {"procedure_id": "test-value", "version_id": "test-value"}
        },
    }
    instance = UpdateAgentRequest.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
