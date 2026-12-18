import json
from urllib.parse import parse_qs, urlparse

import pytest
import requests

import elevenlabs.net.request_chain.handlers.http_handler as http_handler_module
from elevenlabs.base_client import BaseElevenLabs

BASE_URL = "https://wire-test.example.com"

# Every request-shape test in this module, asserted against the collected count below. pytest
# silently skips a file or function whose name does not match its collection globs, so a green
# run proves nothing on its own -- this makes a dropped test fail the suite instead.
EXPECTED_REQUEST_TESTS = 10


class CapturedRequest:
    """A single outbound request, as the SDK actually serialized it for `requests`."""

    def __init__(self, method, url, kwargs):
        self.method = method
        self.url = url
        self.headers = kwargs.get("headers") or {}
        self.json_body = kwargs.get("json")
        self.data = kwargs.get("data")

    @property
    def path(self):
        return urlparse(self.url).path

    @property
    def query(self):
        return parse_qs(urlparse(self.url).query)

    @property
    def cookie_header(self):
        return self.headers.get("Cookie", "")


class _Transport:
    """Stands in for `requests.request`, recording the call and returning a canned response."""

    def __init__(self, status, body, media_type):
        self._status = status
        self._body = body
        self._media_type = media_type
        self.captured = []

    def __call__(self, method, url, **kwargs):
        self.captured.append(CapturedRequest(method, url, kwargs))
        response = requests.Response()
        response.status_code = self._status
        response.url = url
        response.headers["Content-Type"] = self._media_type
        response._content = (
            json.dumps(self._body).encode("utf-8") if self._body is not None else b""
        )
        return response


@pytest.fixture
def transport(monkeypatch):
    def _install(status, body, media_type="application/json"):
        stub = _Transport(status, body, media_type)
        monkeypatch.setattr(http_handler_module.requests, "request", stub)
        return stub

    return _install


def test_collects_every_generated_request_test(request):
    """
    Guards against pytest silently dropping a generated test from this module.

    Counts what pytest actually COLLECTED from this file, via the session, rather than what the
    module defines: scanning `globals()` would still pass if `python_functions` stopped matching
    these names, since the functions would remain defined either way.
    """
    collected = [
        item
        for item in request.session.items
        if item.nodeid.startswith(
            f"{request.node.fspath.relto(request.config.rootdir)}::"
        )
        and item.name.endswith("_sends_real_wire_request")
    ]
    assert len(collected) == EXPECTED_REQUEST_TESTS


def test_create_sends_real_wire_request(transport):
    stub = transport(200, {"agent_id": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents

    result = service.create(
        enable_versioning=True,
        conversation_config={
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
                "noisy_environment_detection": True,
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
                "dynamic_variables": {},
                "disable_first_message_interruptions": True,
                "max_conversation_duration_message": "test-value",
                "text_behavior_overrides": {"key": {}},
                "subagent_config": {},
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
                    "cascade_timeout_seconds": 2,
                },
            },
        },
        platform_settings={
            "evaluation": {
                "criteria": [
                    {
                        "id": "test-value",
                        "name": "test-value",
                        "conversation_goal_prompt": "test-value",
                        "use_knowledge_base": True,
                        "max_score": 1,
                        "score_instructions": "test-value",
                    }
                ]
            },
            "widget": {
                "variant": "tiny",
                "placement": "top-left",
                "expandable": "never",
                "avatar": {
                    "color_1": "test-value",
                    "color_2": "test-value",
                    "type": "orb",
                },
                "feedback_mode": "none",
                "end_feedback": {},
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
                "markdown_link_allowed_hosts": [{"hostname": "test-value"}],
                "markdown_link_include_www": True,
                "markdown_link_allow_http": True,
                "mic_muting_enabled": True,
                "transcript_enabled": True,
                "text_input_enabled": True,
                "conversation_mode_toggle_enabled": True,
                "default_expanded": True,
                "always_expanded": True,
                "dismissible": True,
                "start_collapsed": "never",
                "show_agent_status": True,
                "show_conversation_id": True,
                "strip_audio_tags": True,
                "syntax_highlight_theme": "light",
                "text_contents": {
                    "main_label": "test-value",
                    "start_call": "test-value",
                    "start_chat": "test-value",
                    "new_call": "test-value",
                    "resume_call": "test-value",
                    "end_call": "test-value",
                    "end_chat": "test-value",
                    "mute_microphone": "test-value",
                    "change_language": "test-value",
                    "collapse": "test-value",
                    "expand": "test-value",
                    "expand_widget": "test-value",
                    "collapse_widget": "test-value",
                    "dismiss": "test-value",
                    "open_chat": "test-value",
                    "copied": "test-value",
                    "accept_terms": "test-value",
                    "dismiss_terms": "test-value",
                    "end_chat_confirmation_title": "test-value",
                    "end_chat_confirmation_description": "test-value",
                    "end_call_confirmation_title": "test-value",
                    "end_call_confirmation_description": "test-value",
                    "end_call_confirm": "test-value",
                    "cancel_end_confirmation": "test-value",
                    "listening_status": "test-value",
                    "speaking_status": "test-value",
                    "connecting_status": "test-value",
                    "reconnecting_status": "test-value",
                    "chatting_status": "test-value",
                    "queue_waiting_status": "test-value",
                    "queue_waiting_status_short": "test-value",
                    "input_label": "test-value",
                    "input_placeholder": "test-value",
                    "input_placeholder_text_only": "test-value",
                    "input_placeholder_new_conversation": "test-value",
                    "user_ended_conversation": "test-value",
                    "agent_ended_conversation": "test-value",
                    "conversation_id": "test-value",
                    "error_occurred": "test-value",
                    "queue_timed_out": "test-value",
                    "copy_id": "test-value",
                    "initiate_feedback": "test-value",
                    "request_follow_up_feedback": "test-value",
                    "thanks_for_feedback": "test-value",
                    "thanks_for_feedback_details": "test-value",
                    "follow_up_feedback_placeholder": "test-value",
                    "submit": "test-value",
                    "go_back": "test-value",
                    "send_message": "test-value",
                    "text_mode": "test-value",
                    "voice_mode": "test-value",
                    "voice_mode_label": "test-value",
                    "text_mode_label": "test-value",
                    "switched_to_text_mode": "test-value",
                    "switched_to_voice_mode": "test-value",
                    "copy": "test-value",
                    "download": "test-value",
                    "wrap": "test-value",
                    "agent_working": "test-value",
                    "agent_done": "test-value",
                    "agent_error": "test-value",
                    "attach_file": "test-value",
                    "remove_file": "test-value",
                    "file_upload_error": "test-value",
                    "file_type_unsupported": "test-value",
                    "file_too_large": "test-value",
                    "file_limit_reached": "test-value",
                    "typing_indicator": "test-value",
                    "thinking_status": "test-value",
                    "rich_content_unavailable": "test-value",
                    "carousel_previous": "test-value",
                    "carousel_next": "test-value",
                    "new_message": "test-value",
                    "new_messages": "test-value",
                },
                "styles": {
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
                },
                "show_resize_button": True,
                "end_confirmation_enabled": True,
                "mobile_fullscreen": True,
                "transcript_speech_sync_enabled": True,
                "layout": "default",
                "language_selector": True,
                "supports_text_only": True,
                "custom_avatar_path": "test-value",
                "language_presets": {
                    "key": {
                        "terms_text": "test-value",
                        "terms_html": "test-value",
                        "terms_key": "test-value",
                    }
                },
            },
            "data_collection": {
                "key": {
                    "type": "boolean",
                    "description": "test-value",
                    "enum": ["test-value"],
                    "is_system_provided": True,
                    "dynamic_variable": "test-value",
                    "allowed_values": {
                        "dynamic_variable": "test-value",
                        "skip_if_missing": True,
                    },
                    "allowed_values_dynamic_variable": "test-value",
                    "constant_value": "test-value",
                    "is_omitted": True,
                    "name": "test-value",
                    "llm": "gpt-4o-mini",
                }
            },
            "data_collection_scopes": {"key": "conversation"},
            "analysis_items": {
                "evaluation_criteria": [
                    {
                        "source": "user",
                        "analysis_item_id": "test-value",
                        "version_id": "test-value",
                        "additional_version_ids": ["test-value"],
                        "weight": 1,
                    }
                ],
                "data_collection": [
                    {
                        "source": "user",
                        "analysis_item_id": "test-value",
                        "version_id": "test-value",
                    }
                ],
            },
            "overrides": {
                "conversation_config_override": {},
                "custom_llm_extra_body": True,
                "enable_conversation_initiation_client_data_from_webhook": True,
                "enable_starting_workflow_node_id_from_client": True,
                "enable_procedure_ids_from_client": True,
            },
            "workspace_overrides": {
                "conversation_initiation_client_data_webhook": {
                    "url": "test-value",
                    "request_headers": {"key": "test-value"},
                },
                "webhooks": {
                    "post_call_webhook_id": "test-value",
                    "include_envelope": True,
                    "exclude_transcript": True,
                    "lite_payload": True,
                    "audio_as_url": True,
                    "send_audio": True,
                },
            },
            "testing": {
                "attached_tests": [
                    {"test_id": "test-value", "workflow_node_id": "test-value"}
                ]
            },
            "archived": True,
            "guardrails": {
                "version": "1",
                "focus": {"is_enabled": True},
                "prompt_injection": {"is_enabled": True},
                "synthetic_voice": {"is_enabled": True},
                "human_voice": {"is_enabled": True},
                "content": {},
                "custom": {},
            },
            "summary_language": "test-value",
            "auto_translate_transcript_to_app_language": True,
            "auth": {
                "enable_auth": True,
                "allowlist": [{"hostname": "test-value"}],
                "require_origin_header": True,
                "shareable_token": "test-value",
            },
            "call_limits": {
                "agent_concurrency_limit": 1,
                "daily_limit": 1,
                "bursting_enabled": True,
            },
            "queueing_config": {
                "enabled": True,
                "wait_timeout_seconds": 1800,
                "hold_audio": {
                    "audio_path": "test-value",
                    "audio_url": "test-value",
                    "original_filename": "test-value",
                    "duration_secs": 1,
                    "size_bytes": 1,
                },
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
            "trust_context": "unknown",
            "analysis_llm": "gpt-4o-mini",
            "topic_discovery": {},
            "sentiment_analysis": {},
            "alerting": {
                "monitor_configs": {
                    "key": {
                        "enabled": True,
                        "threshold": 0,
                        "relative_increase_threshold": 0,
                        "min_failure_count": 1,
                        "min_history_bucket_count": 1,
                        "min_sample_count": 1,
                        "suspect_trigger_threshold": 1,
                        "auto_resolve_after_inactive_minutes": 1,
                    }
                },
                "auto_resolve_after_inactive_minutes": 1,
                "environments": ["test-value"],
                "notifiers": [{"webhook_id": "test-value", "type": "webhook"}],
            },
        },
        workflow={
            "edges": {
                "key": {
                    "source": "test-value",
                    "target": "test-value",
                    "forward_condition": {
                        "label": "test-value",
                        "type": "unconditional",
                    },
                    "backward_condition": {
                        "label": "test-value",
                        "type": "unconditional",
                    },
                    "reroutes": [{"x": 1, "y": 1}],
                }
            },
            "nodes": {
                "key": {
                    "label": "test-value",
                    "edge_order": ["test-value"],
                    "type": "start",
                }
            },
            "prevent_subagent_loops": True,
        },
        name="test-value",
        tags=["test-value"],
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/agents/create"
    assert captured.query.get("enable_versioning") == ["true"]
    assert captured.json_body == {
        "conversation_config": {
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
                "noisy_environment_detection": True,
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
                "dynamic_variables": {},
                "disable_first_message_interruptions": True,
                "max_conversation_duration_message": "test-value",
                "text_behavior_overrides": {"key": {}},
                "subagent_config": {},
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
                    "cascade_timeout_seconds": 2,
                },
            },
        },
        "platform_settings": {
            "evaluation": {
                "criteria": [
                    {
                        "id": "test-value",
                        "name": "test-value",
                        "conversation_goal_prompt": "test-value",
                        "use_knowledge_base": True,
                        "max_score": 1,
                        "score_instructions": "test-value",
                    }
                ]
            },
            "widget": {
                "variant": "tiny",
                "placement": "top-left",
                "expandable": "never",
                "avatar": {
                    "color_1": "test-value",
                    "color_2": "test-value",
                    "type": "orb",
                },
                "feedback_mode": "none",
                "end_feedback": {},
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
                "markdown_link_allowed_hosts": [{"hostname": "test-value"}],
                "markdown_link_include_www": True,
                "markdown_link_allow_http": True,
                "mic_muting_enabled": True,
                "transcript_enabled": True,
                "text_input_enabled": True,
                "conversation_mode_toggle_enabled": True,
                "default_expanded": True,
                "always_expanded": True,
                "dismissible": True,
                "start_collapsed": "never",
                "show_agent_status": True,
                "show_conversation_id": True,
                "strip_audio_tags": True,
                "syntax_highlight_theme": "light",
                "text_contents": {
                    "main_label": "test-value",
                    "start_call": "test-value",
                    "start_chat": "test-value",
                    "new_call": "test-value",
                    "resume_call": "test-value",
                    "end_call": "test-value",
                    "end_chat": "test-value",
                    "mute_microphone": "test-value",
                    "change_language": "test-value",
                    "collapse": "test-value",
                    "expand": "test-value",
                    "expand_widget": "test-value",
                    "collapse_widget": "test-value",
                    "dismiss": "test-value",
                    "open_chat": "test-value",
                    "copied": "test-value",
                    "accept_terms": "test-value",
                    "dismiss_terms": "test-value",
                    "end_chat_confirmation_title": "test-value",
                    "end_chat_confirmation_description": "test-value",
                    "end_call_confirmation_title": "test-value",
                    "end_call_confirmation_description": "test-value",
                    "end_call_confirm": "test-value",
                    "cancel_end_confirmation": "test-value",
                    "listening_status": "test-value",
                    "speaking_status": "test-value",
                    "connecting_status": "test-value",
                    "reconnecting_status": "test-value",
                    "chatting_status": "test-value",
                    "queue_waiting_status": "test-value",
                    "queue_waiting_status_short": "test-value",
                    "input_label": "test-value",
                    "input_placeholder": "test-value",
                    "input_placeholder_text_only": "test-value",
                    "input_placeholder_new_conversation": "test-value",
                    "user_ended_conversation": "test-value",
                    "agent_ended_conversation": "test-value",
                    "conversation_id": "test-value",
                    "error_occurred": "test-value",
                    "queue_timed_out": "test-value",
                    "copy_id": "test-value",
                    "initiate_feedback": "test-value",
                    "request_follow_up_feedback": "test-value",
                    "thanks_for_feedback": "test-value",
                    "thanks_for_feedback_details": "test-value",
                    "follow_up_feedback_placeholder": "test-value",
                    "submit": "test-value",
                    "go_back": "test-value",
                    "send_message": "test-value",
                    "text_mode": "test-value",
                    "voice_mode": "test-value",
                    "voice_mode_label": "test-value",
                    "text_mode_label": "test-value",
                    "switched_to_text_mode": "test-value",
                    "switched_to_voice_mode": "test-value",
                    "copy": "test-value",
                    "download": "test-value",
                    "wrap": "test-value",
                    "agent_working": "test-value",
                    "agent_done": "test-value",
                    "agent_error": "test-value",
                    "attach_file": "test-value",
                    "remove_file": "test-value",
                    "file_upload_error": "test-value",
                    "file_type_unsupported": "test-value",
                    "file_too_large": "test-value",
                    "file_limit_reached": "test-value",
                    "typing_indicator": "test-value",
                    "thinking_status": "test-value",
                    "rich_content_unavailable": "test-value",
                    "carousel_previous": "test-value",
                    "carousel_next": "test-value",
                    "new_message": "test-value",
                    "new_messages": "test-value",
                },
                "styles": {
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
                },
                "show_resize_button": True,
                "end_confirmation_enabled": True,
                "mobile_fullscreen": True,
                "transcript_speech_sync_enabled": True,
                "layout": "default",
                "language_selector": True,
                "supports_text_only": True,
                "custom_avatar_path": "test-value",
                "language_presets": {
                    "key": {
                        "terms_text": "test-value",
                        "terms_html": "test-value",
                        "terms_key": "test-value",
                    }
                },
            },
            "data_collection": {
                "key": {
                    "type": "boolean",
                    "description": "test-value",
                    "enum": ["test-value"],
                    "is_system_provided": True,
                    "dynamic_variable": "test-value",
                    "allowed_values": {
                        "dynamic_variable": "test-value",
                        "skip_if_missing": True,
                    },
                    "allowed_values_dynamic_variable": "test-value",
                    "constant_value": "test-value",
                    "is_omitted": True,
                    "name": "test-value",
                    "llm": "gpt-4o-mini",
                }
            },
            "data_collection_scopes": {"key": "conversation"},
            "analysis_items": {
                "evaluation_criteria": [
                    {
                        "source": "user",
                        "analysis_item_id": "test-value",
                        "version_id": "test-value",
                        "additional_version_ids": ["test-value"],
                        "weight": 1,
                    }
                ],
                "data_collection": [
                    {
                        "source": "user",
                        "analysis_item_id": "test-value",
                        "version_id": "test-value",
                    }
                ],
            },
            "overrides": {
                "conversation_config_override": {},
                "custom_llm_extra_body": True,
                "enable_conversation_initiation_client_data_from_webhook": True,
                "enable_starting_workflow_node_id_from_client": True,
                "enable_procedure_ids_from_client": True,
            },
            "workspace_overrides": {
                "conversation_initiation_client_data_webhook": {
                    "url": "test-value",
                    "request_headers": {"key": "test-value"},
                },
                "webhooks": {
                    "post_call_webhook_id": "test-value",
                    "include_envelope": True,
                    "exclude_transcript": True,
                    "lite_payload": True,
                    "audio_as_url": True,
                    "send_audio": True,
                },
            },
            "testing": {
                "attached_tests": [
                    {"test_id": "test-value", "workflow_node_id": "test-value"}
                ]
            },
            "archived": True,
            "guardrails": {
                "version": "1",
                "focus": {"is_enabled": True},
                "prompt_injection": {"is_enabled": True},
                "synthetic_voice": {"is_enabled": True},
                "human_voice": {"is_enabled": True},
                "content": {},
                "custom": {},
            },
            "summary_language": "test-value",
            "auto_translate_transcript_to_app_language": True,
            "auth": {
                "enable_auth": True,
                "allowlist": [{"hostname": "test-value"}],
                "require_origin_header": True,
                "shareable_token": "test-value",
            },
            "call_limits": {
                "agent_concurrency_limit": 1,
                "daily_limit": 1,
                "bursting_enabled": True,
            },
            "queueing_config": {
                "enabled": True,
                "wait_timeout_seconds": 1800,
                "hold_audio": {
                    "audio_path": "test-value",
                    "audio_url": "test-value",
                    "original_filename": "test-value",
                    "duration_secs": 1,
                    "size_bytes": 1,
                },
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
            "trust_context": "unknown",
            "analysis_llm": "gpt-4o-mini",
            "topic_discovery": {},
            "sentiment_analysis": {},
            "alerting": {
                "monitor_configs": {
                    "key": {
                        "enabled": True,
                        "threshold": 0,
                        "relative_increase_threshold": 0,
                        "min_failure_count": 1,
                        "min_history_bucket_count": 1,
                        "min_sample_count": 1,
                        "suspect_trigger_threshold": 1,
                        "auto_resolve_after_inactive_minutes": 1,
                    }
                },
                "auto_resolve_after_inactive_minutes": 1,
                "environments": ["test-value"],
                "notifiers": [{"webhook_id": "test-value", "type": "webhook"}],
            },
        },
        "workflow": {
            "edges": {
                "key": {
                    "source": "test-value",
                    "target": "test-value",
                    "forward_condition": {
                        "label": "test-value",
                        "type": "unconditional",
                    },
                    "backward_condition": {
                        "label": "test-value",
                        "type": "unconditional",
                    },
                    "reroutes": [{"x": 1, "y": 1}],
                }
            },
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
    }
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "agent_id": "test-value",
            "name": "test-value",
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
            "metadata": {"created_at_unix_secs": 1, "updated_at_unix_secs": 1},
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
                "safety": {
                    "is_blocked_ivc": True,
                    "is_blocked_non_ivc": True,
                    "ignore_safety_evaluation": True,
                },
            },
            "phone_numbers": [
                {
                    "phone_number": "test-value",
                    "label": "test-value",
                    "supports_inbound": True,
                    "supports_outbound": True,
                    "phone_number_id": "test-value",
                    "provider": "twilio",
                }
            ],
            "whatsapp_accounts": [
                {
                    "business_account_id": "test-value",
                    "phone_number_id": "test-value",
                    "business_account_name": "test-value",
                    "phone_number_name": "test-value",
                    "phone_number": "test-value",
                    "account_type": "cloud_api",
                    "assigned_agent_id": "test-value",
                    "enable_messaging": True,
                    "enable_audio_message_response": True,
                    "enable_typing_indicator": True,
                    "assigned_agent_name": "test-value",
                    "is_token_expired": True,
                }
            ],
            "workflow": {
                "edges": {
                    "key": {
                        "source": "test-value",
                        "target": "test-value",
                        "forward_condition": {
                            "label": "test-value",
                            "type": "unconditional",
                        },
                        "backward_condition": {
                            "label": "test-value",
                            "type": "unconditional",
                        },
                        "reroutes": [{"x": 1, "y": 1}],
                    }
                },
                "nodes": {
                    "key": {
                        "type": "start",
                        "label": "test-value",
                        "position": {"x": 1, "y": 1},
                        "edge_order": ["test-value"],
                    }
                },
                "prevent_subagent_loops": True,
            },
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
            "tags": ["test-value"],
            "version_id": "test-value",
            "branch_id": "test-value",
            "main_branch_id": "test-value",
            "procedures": {
                "key": {
                    "procedure_id": "test-value",
                    "version_id": "test-value",
                    "name": "test-value",
                    "type": "free_form",
                    "trigger": "test-value",
                    "referenced_tool_ids": ["test-value"],
                    "referenced_kb_ids": ["test-value"],
                    "referenced_procedure_ids": ["test-value"],
                    "referenced_dynamic_variables": ["test-value"],
                    "written_dynamic_variables": ["test-value"],
                    "folder_parent_id": "test-value",
                    "visibility": {
                        "expression": {"type": "string_literal", "value": "test-value"}
                    },
                }
            },
            "default_hold_audio_url": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents

    result = service.get(
        agent_id="test-value",
        version_id="test-value",
        branch_id="test-value",
        include_procedure_generated_workflow_elements=True,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/agents/test-value"
    assert captured.query.get("version_id") == ["test-value"]
    assert captured.query.get("branch_id") == ["test-value"]
    assert captured.query.get("include_procedure_generated_workflow_elements") == [
        "true"
    ]
    assert result is not None


def test_update_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "agent_id": "test-value",
            "name": "test-value",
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
            "metadata": {"created_at_unix_secs": 1, "updated_at_unix_secs": 1},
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
                "safety": {
                    "is_blocked_ivc": True,
                    "is_blocked_non_ivc": True,
                    "ignore_safety_evaluation": True,
                },
            },
            "phone_numbers": [
                {
                    "phone_number": "test-value",
                    "label": "test-value",
                    "supports_inbound": True,
                    "supports_outbound": True,
                    "phone_number_id": "test-value",
                    "provider": "twilio",
                }
            ],
            "whatsapp_accounts": [
                {
                    "business_account_id": "test-value",
                    "phone_number_id": "test-value",
                    "business_account_name": "test-value",
                    "phone_number_name": "test-value",
                    "phone_number": "test-value",
                    "account_type": "cloud_api",
                    "assigned_agent_id": "test-value",
                    "enable_messaging": True,
                    "enable_audio_message_response": True,
                    "enable_typing_indicator": True,
                    "assigned_agent_name": "test-value",
                    "is_token_expired": True,
                }
            ],
            "workflow": {
                "edges": {
                    "key": {
                        "source": "test-value",
                        "target": "test-value",
                        "forward_condition": {
                            "label": "test-value",
                            "type": "unconditional",
                        },
                        "backward_condition": {
                            "label": "test-value",
                            "type": "unconditional",
                        },
                        "reroutes": [{"x": 1, "y": 1}],
                    }
                },
                "nodes": {
                    "key": {
                        "type": "start",
                        "label": "test-value",
                        "position": {"x": 1, "y": 1},
                        "edge_order": ["test-value"],
                    }
                },
                "prevent_subagent_loops": True,
            },
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
            "tags": ["test-value"],
            "version_id": "test-value",
            "branch_id": "test-value",
            "main_branch_id": "test-value",
            "procedures": {
                "key": {
                    "procedure_id": "test-value",
                    "version_id": "test-value",
                    "name": "test-value",
                    "type": "free_form",
                    "trigger": "test-value",
                    "referenced_tool_ids": ["test-value"],
                    "referenced_kb_ids": ["test-value"],
                    "referenced_procedure_ids": ["test-value"],
                    "referenced_dynamic_variables": ["test-value"],
                    "written_dynamic_variables": ["test-value"],
                    "folder_parent_id": "test-value",
                    "visibility": {
                        "expression": {"type": "string_literal", "value": "test-value"}
                    },
                }
            },
            "default_hold_audio_url": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents

    result = service.update(
        agent_id="test-value",
        enable_versioning_if_not_enabled=True,
        branch_id="test-value",
        include_procedure_generated_workflow_elements=True,
        conversation_config={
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
                "noisy_environment_detection": True,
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
                "dynamic_variables": {},
                "disable_first_message_interruptions": True,
                "max_conversation_duration_message": "test-value",
                "text_behavior_overrides": {"key": {}},
                "subagent_config": {},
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
                    "cascade_timeout_seconds": 2,
                },
            },
        },
        platform_settings={
            "evaluation": {
                "criteria": [
                    {
                        "id": "test-value",
                        "name": "test-value",
                        "conversation_goal_prompt": "test-value",
                        "use_knowledge_base": True,
                        "max_score": 1,
                        "score_instructions": "test-value",
                    }
                ]
            },
            "widget": {
                "variant": "tiny",
                "placement": "top-left",
                "expandable": "never",
                "avatar": {
                    "color_1": "test-value",
                    "color_2": "test-value",
                    "type": "orb",
                },
                "feedback_mode": "none",
                "end_feedback": {},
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
                "markdown_link_allowed_hosts": [{"hostname": "test-value"}],
                "markdown_link_include_www": True,
                "markdown_link_allow_http": True,
                "mic_muting_enabled": True,
                "transcript_enabled": True,
                "text_input_enabled": True,
                "conversation_mode_toggle_enabled": True,
                "default_expanded": True,
                "always_expanded": True,
                "dismissible": True,
                "start_collapsed": "never",
                "show_agent_status": True,
                "show_conversation_id": True,
                "strip_audio_tags": True,
                "syntax_highlight_theme": "light",
                "text_contents": {
                    "main_label": "test-value",
                    "start_call": "test-value",
                    "start_chat": "test-value",
                    "new_call": "test-value",
                    "resume_call": "test-value",
                    "end_call": "test-value",
                    "end_chat": "test-value",
                    "mute_microphone": "test-value",
                    "change_language": "test-value",
                    "collapse": "test-value",
                    "expand": "test-value",
                    "expand_widget": "test-value",
                    "collapse_widget": "test-value",
                    "dismiss": "test-value",
                    "open_chat": "test-value",
                    "copied": "test-value",
                    "accept_terms": "test-value",
                    "dismiss_terms": "test-value",
                    "end_chat_confirmation_title": "test-value",
                    "end_chat_confirmation_description": "test-value",
                    "end_call_confirmation_title": "test-value",
                    "end_call_confirmation_description": "test-value",
                    "end_call_confirm": "test-value",
                    "cancel_end_confirmation": "test-value",
                    "listening_status": "test-value",
                    "speaking_status": "test-value",
                    "connecting_status": "test-value",
                    "reconnecting_status": "test-value",
                    "chatting_status": "test-value",
                    "queue_waiting_status": "test-value",
                    "queue_waiting_status_short": "test-value",
                    "input_label": "test-value",
                    "input_placeholder": "test-value",
                    "input_placeholder_text_only": "test-value",
                    "input_placeholder_new_conversation": "test-value",
                    "user_ended_conversation": "test-value",
                    "agent_ended_conversation": "test-value",
                    "conversation_id": "test-value",
                    "error_occurred": "test-value",
                    "queue_timed_out": "test-value",
                    "copy_id": "test-value",
                    "initiate_feedback": "test-value",
                    "request_follow_up_feedback": "test-value",
                    "thanks_for_feedback": "test-value",
                    "thanks_for_feedback_details": "test-value",
                    "follow_up_feedback_placeholder": "test-value",
                    "submit": "test-value",
                    "go_back": "test-value",
                    "send_message": "test-value",
                    "text_mode": "test-value",
                    "voice_mode": "test-value",
                    "voice_mode_label": "test-value",
                    "text_mode_label": "test-value",
                    "switched_to_text_mode": "test-value",
                    "switched_to_voice_mode": "test-value",
                    "copy": "test-value",
                    "download": "test-value",
                    "wrap": "test-value",
                    "agent_working": "test-value",
                    "agent_done": "test-value",
                    "agent_error": "test-value",
                    "attach_file": "test-value",
                    "remove_file": "test-value",
                    "file_upload_error": "test-value",
                    "file_type_unsupported": "test-value",
                    "file_too_large": "test-value",
                    "file_limit_reached": "test-value",
                    "typing_indicator": "test-value",
                    "thinking_status": "test-value",
                    "rich_content_unavailable": "test-value",
                    "carousel_previous": "test-value",
                    "carousel_next": "test-value",
                    "new_message": "test-value",
                    "new_messages": "test-value",
                },
                "styles": {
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
                },
                "show_resize_button": True,
                "end_confirmation_enabled": True,
                "mobile_fullscreen": True,
                "transcript_speech_sync_enabled": True,
                "layout": "default",
                "language_selector": True,
                "supports_text_only": True,
                "custom_avatar_path": "test-value",
                "language_presets": {
                    "key": {
                        "terms_text": "test-value",
                        "terms_html": "test-value",
                        "terms_key": "test-value",
                    }
                },
            },
            "data_collection": {
                "key": {
                    "type": "boolean",
                    "description": "test-value",
                    "enum": ["test-value"],
                    "is_system_provided": True,
                    "dynamic_variable": "test-value",
                    "allowed_values": {
                        "dynamic_variable": "test-value",
                        "skip_if_missing": True,
                    },
                    "allowed_values_dynamic_variable": "test-value",
                    "constant_value": "test-value",
                    "is_omitted": True,
                    "name": "test-value",
                    "llm": "gpt-4o-mini",
                }
            },
            "data_collection_scopes": {"key": "conversation"},
            "analysis_items": {
                "evaluation_criteria": [
                    {
                        "source": "user",
                        "analysis_item_id": "test-value",
                        "version_id": "test-value",
                        "additional_version_ids": ["test-value"],
                        "weight": 1,
                    }
                ],
                "data_collection": [
                    {
                        "source": "user",
                        "analysis_item_id": "test-value",
                        "version_id": "test-value",
                    }
                ],
            },
            "overrides": {
                "conversation_config_override": {},
                "custom_llm_extra_body": True,
                "enable_conversation_initiation_client_data_from_webhook": True,
                "enable_starting_workflow_node_id_from_client": True,
                "enable_procedure_ids_from_client": True,
            },
            "workspace_overrides": {
                "conversation_initiation_client_data_webhook": {
                    "url": "test-value",
                    "request_headers": {"key": "test-value"},
                },
                "webhooks": {
                    "post_call_webhook_id": "test-value",
                    "include_envelope": True,
                    "exclude_transcript": True,
                    "lite_payload": True,
                    "audio_as_url": True,
                    "send_audio": True,
                },
            },
            "testing": {
                "attached_tests": [
                    {"test_id": "test-value", "workflow_node_id": "test-value"}
                ]
            },
            "archived": True,
            "guardrails": {
                "version": "1",
                "focus": {"is_enabled": True},
                "prompt_injection": {"is_enabled": True},
                "synthetic_voice": {"is_enabled": True},
                "human_voice": {"is_enabled": True},
                "content": {},
                "custom": {},
            },
            "summary_language": "test-value",
            "auto_translate_transcript_to_app_language": True,
            "auth": {
                "enable_auth": True,
                "allowlist": [{"hostname": "test-value"}],
                "require_origin_header": True,
                "shareable_token": "test-value",
            },
            "call_limits": {
                "agent_concurrency_limit": 1,
                "daily_limit": 1,
                "bursting_enabled": True,
            },
            "queueing_config": {
                "enabled": True,
                "wait_timeout_seconds": 1800,
                "hold_audio": {
                    "audio_path": "test-value",
                    "audio_url": "test-value",
                    "original_filename": "test-value",
                    "duration_secs": 1,
                    "size_bytes": 1,
                },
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
            "trust_context": "unknown",
            "analysis_llm": "gpt-4o-mini",
            "topic_discovery": {},
            "sentiment_analysis": {},
            "alerting": {
                "monitor_configs": {
                    "key": {
                        "enabled": True,
                        "threshold": 0,
                        "relative_increase_threshold": 0,
                        "min_failure_count": 1,
                        "min_history_bucket_count": 1,
                        "min_sample_count": 1,
                        "suspect_trigger_threshold": 1,
                        "auto_resolve_after_inactive_minutes": 1,
                    }
                },
                "auto_resolve_after_inactive_minutes": 1,
                "environments": ["test-value"],
                "notifiers": [{"webhook_id": "test-value", "type": "webhook"}],
            },
        },
        workflow={
            "edges": {
                "key": {
                    "source": "test-value",
                    "target": "test-value",
                    "forward_condition": {
                        "label": "test-value",
                        "type": "unconditional",
                    },
                    "backward_condition": {
                        "label": "test-value",
                        "type": "unconditional",
                    },
                    "reroutes": [{"x": 1, "y": 1}],
                }
            },
            "nodes": {
                "key": {
                    "label": "test-value",
                    "edge_order": ["test-value"],
                    "type": "start",
                }
            },
            "prevent_subagent_loops": True,
        },
        name="test-value",
        tags=["test-value"],
        version_description="test-value",
        procedures={"key": {"procedure_id": "test-value", "version_id": "test-value"}},
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PATCH"
    assert captured.path == "/v1/convai/agents/test-value"
    assert captured.query.get("enable_versioning_if_not_enabled") == ["true"]
    assert captured.query.get("branch_id") == ["test-value"]
    assert captured.query.get("include_procedure_generated_workflow_elements") == [
        "true"
    ]
    assert captured.json_body == {
        "conversation_config": {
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
                "noisy_environment_detection": True,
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
                "dynamic_variables": {},
                "disable_first_message_interruptions": True,
                "max_conversation_duration_message": "test-value",
                "text_behavior_overrides": {"key": {}},
                "subagent_config": {},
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
                    "cascade_timeout_seconds": 2,
                },
            },
        },
        "platform_settings": {
            "evaluation": {
                "criteria": [
                    {
                        "id": "test-value",
                        "name": "test-value",
                        "conversation_goal_prompt": "test-value",
                        "use_knowledge_base": True,
                        "max_score": 1,
                        "score_instructions": "test-value",
                    }
                ]
            },
            "widget": {
                "variant": "tiny",
                "placement": "top-left",
                "expandable": "never",
                "avatar": {
                    "color_1": "test-value",
                    "color_2": "test-value",
                    "type": "orb",
                },
                "feedback_mode": "none",
                "end_feedback": {},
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
                "markdown_link_allowed_hosts": [{"hostname": "test-value"}],
                "markdown_link_include_www": True,
                "markdown_link_allow_http": True,
                "mic_muting_enabled": True,
                "transcript_enabled": True,
                "text_input_enabled": True,
                "conversation_mode_toggle_enabled": True,
                "default_expanded": True,
                "always_expanded": True,
                "dismissible": True,
                "start_collapsed": "never",
                "show_agent_status": True,
                "show_conversation_id": True,
                "strip_audio_tags": True,
                "syntax_highlight_theme": "light",
                "text_contents": {
                    "main_label": "test-value",
                    "start_call": "test-value",
                    "start_chat": "test-value",
                    "new_call": "test-value",
                    "resume_call": "test-value",
                    "end_call": "test-value",
                    "end_chat": "test-value",
                    "mute_microphone": "test-value",
                    "change_language": "test-value",
                    "collapse": "test-value",
                    "expand": "test-value",
                    "expand_widget": "test-value",
                    "collapse_widget": "test-value",
                    "dismiss": "test-value",
                    "open_chat": "test-value",
                    "copied": "test-value",
                    "accept_terms": "test-value",
                    "dismiss_terms": "test-value",
                    "end_chat_confirmation_title": "test-value",
                    "end_chat_confirmation_description": "test-value",
                    "end_call_confirmation_title": "test-value",
                    "end_call_confirmation_description": "test-value",
                    "end_call_confirm": "test-value",
                    "cancel_end_confirmation": "test-value",
                    "listening_status": "test-value",
                    "speaking_status": "test-value",
                    "connecting_status": "test-value",
                    "reconnecting_status": "test-value",
                    "chatting_status": "test-value",
                    "queue_waiting_status": "test-value",
                    "queue_waiting_status_short": "test-value",
                    "input_label": "test-value",
                    "input_placeholder": "test-value",
                    "input_placeholder_text_only": "test-value",
                    "input_placeholder_new_conversation": "test-value",
                    "user_ended_conversation": "test-value",
                    "agent_ended_conversation": "test-value",
                    "conversation_id": "test-value",
                    "error_occurred": "test-value",
                    "queue_timed_out": "test-value",
                    "copy_id": "test-value",
                    "initiate_feedback": "test-value",
                    "request_follow_up_feedback": "test-value",
                    "thanks_for_feedback": "test-value",
                    "thanks_for_feedback_details": "test-value",
                    "follow_up_feedback_placeholder": "test-value",
                    "submit": "test-value",
                    "go_back": "test-value",
                    "send_message": "test-value",
                    "text_mode": "test-value",
                    "voice_mode": "test-value",
                    "voice_mode_label": "test-value",
                    "text_mode_label": "test-value",
                    "switched_to_text_mode": "test-value",
                    "switched_to_voice_mode": "test-value",
                    "copy": "test-value",
                    "download": "test-value",
                    "wrap": "test-value",
                    "agent_working": "test-value",
                    "agent_done": "test-value",
                    "agent_error": "test-value",
                    "attach_file": "test-value",
                    "remove_file": "test-value",
                    "file_upload_error": "test-value",
                    "file_type_unsupported": "test-value",
                    "file_too_large": "test-value",
                    "file_limit_reached": "test-value",
                    "typing_indicator": "test-value",
                    "thinking_status": "test-value",
                    "rich_content_unavailable": "test-value",
                    "carousel_previous": "test-value",
                    "carousel_next": "test-value",
                    "new_message": "test-value",
                    "new_messages": "test-value",
                },
                "styles": {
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
                },
                "show_resize_button": True,
                "end_confirmation_enabled": True,
                "mobile_fullscreen": True,
                "transcript_speech_sync_enabled": True,
                "layout": "default",
                "language_selector": True,
                "supports_text_only": True,
                "custom_avatar_path": "test-value",
                "language_presets": {
                    "key": {
                        "terms_text": "test-value",
                        "terms_html": "test-value",
                        "terms_key": "test-value",
                    }
                },
            },
            "data_collection": {
                "key": {
                    "type": "boolean",
                    "description": "test-value",
                    "enum": ["test-value"],
                    "is_system_provided": True,
                    "dynamic_variable": "test-value",
                    "allowed_values": {
                        "dynamic_variable": "test-value",
                        "skip_if_missing": True,
                    },
                    "allowed_values_dynamic_variable": "test-value",
                    "constant_value": "test-value",
                    "is_omitted": True,
                    "name": "test-value",
                    "llm": "gpt-4o-mini",
                }
            },
            "data_collection_scopes": {"key": "conversation"},
            "analysis_items": {
                "evaluation_criteria": [
                    {
                        "source": "user",
                        "analysis_item_id": "test-value",
                        "version_id": "test-value",
                        "additional_version_ids": ["test-value"],
                        "weight": 1,
                    }
                ],
                "data_collection": [
                    {
                        "source": "user",
                        "analysis_item_id": "test-value",
                        "version_id": "test-value",
                    }
                ],
            },
            "overrides": {
                "conversation_config_override": {},
                "custom_llm_extra_body": True,
                "enable_conversation_initiation_client_data_from_webhook": True,
                "enable_starting_workflow_node_id_from_client": True,
                "enable_procedure_ids_from_client": True,
            },
            "workspace_overrides": {
                "conversation_initiation_client_data_webhook": {
                    "url": "test-value",
                    "request_headers": {"key": "test-value"},
                },
                "webhooks": {
                    "post_call_webhook_id": "test-value",
                    "include_envelope": True,
                    "exclude_transcript": True,
                    "lite_payload": True,
                    "audio_as_url": True,
                    "send_audio": True,
                },
            },
            "testing": {
                "attached_tests": [
                    {"test_id": "test-value", "workflow_node_id": "test-value"}
                ]
            },
            "archived": True,
            "guardrails": {
                "version": "1",
                "focus": {"is_enabled": True},
                "prompt_injection": {"is_enabled": True},
                "synthetic_voice": {"is_enabled": True},
                "human_voice": {"is_enabled": True},
                "content": {},
                "custom": {},
            },
            "summary_language": "test-value",
            "auto_translate_transcript_to_app_language": True,
            "auth": {
                "enable_auth": True,
                "allowlist": [{"hostname": "test-value"}],
                "require_origin_header": True,
                "shareable_token": "test-value",
            },
            "call_limits": {
                "agent_concurrency_limit": 1,
                "daily_limit": 1,
                "bursting_enabled": True,
            },
            "queueing_config": {
                "enabled": True,
                "wait_timeout_seconds": 1800,
                "hold_audio": {
                    "audio_path": "test-value",
                    "audio_url": "test-value",
                    "original_filename": "test-value",
                    "duration_secs": 1,
                    "size_bytes": 1,
                },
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
            "trust_context": "unknown",
            "analysis_llm": "gpt-4o-mini",
            "topic_discovery": {},
            "sentiment_analysis": {},
            "alerting": {
                "monitor_configs": {
                    "key": {
                        "enabled": True,
                        "threshold": 0,
                        "relative_increase_threshold": 0,
                        "min_failure_count": 1,
                        "min_history_bucket_count": 1,
                        "min_sample_count": 1,
                        "suspect_trigger_threshold": 1,
                        "auto_resolve_after_inactive_minutes": 1,
                    }
                },
                "auto_resolve_after_inactive_minutes": 1,
                "environments": ["test-value"],
                "notifiers": [{"webhook_id": "test-value", "type": "webhook"}],
            },
        },
        "workflow": {
            "edges": {
                "key": {
                    "source": "test-value",
                    "target": "test-value",
                    "forward_condition": {
                        "label": "test-value",
                        "type": "unconditional",
                    },
                    "backward_condition": {
                        "label": "test-value",
                        "type": "unconditional",
                    },
                    "reroutes": [{"x": 1, "y": 1}],
                }
            },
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
    assert result is not None


def test_delete_sends_real_wire_request(transport):
    stub = transport(200, None, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents

    service.delete(agent_id="test-value", force=True)

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert captured.path == "/v1/convai/agents/test-value"
    assert captured.query.get("force") == ["true"]


def test_list_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "agents": [
                {
                    "agent_id": "test-value",
                    "name": "test-value",
                    "voice_id": "test-value",
                    "tags": ["test-value"],
                    "created_at_unix_secs": 1,
                    "updated_at_unix_secs": 1,
                    "access_info": {
                        "is_creator": True,
                        "creator_name": "test-value",
                        "creator_email": "test-value",
                        "role": "admin",
                    },
                    "last_call_time_unix_secs": 1,
                    "archived": True,
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents

    result = service.list(
        page_size=1,
        search="test-value",
        archived=True,
        show_only_owned_agents=True,
        created_by_user_id="test-value",
        tags=["test-value"],
        sort_direction="asc",
        sort_by="name",
        cursor="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/agents"
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("search") == ["test-value"]
    assert captured.query.get("archived") == ["true"]
    assert captured.query.get("show_only_owned_agents") == ["true"]
    assert captured.query.get("created_by_user_id") == ["test-value"]
    assert captured.query.get("tags") == ["test-value"]
    assert captured.query.get("sort_direction") == ["asc"]
    assert captured.query.get("sort_by") == ["name"]
    assert captured.query.get("cursor") == ["test-value"]
    assert result is not None


def test_duplicate_sends_real_wire_request(transport):
    stub = transport(200, {"agent_id": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents

    result = service.duplicate(agent_id="test-value", name="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/agents/test-value/duplicate"
    assert captured.json_body == {"name": "test-value"}
    assert result is not None


def test_run_tests_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "name": "test-value",
            "agent_id": "test-value",
            "branch_id": "test-value",
            "version_id": "test-value",
            "ran_against_draft": True,
            "created_at": 1,
            "folder_id": "test-value",
            "repeat_count": 1,
            "cancelled": True,
            "bucketing_status": "pending",
            "result_groups": [
                {
                    "test_id": "test-value",
                    "test_name": "test-value",
                    "workflow_node_id": "test-value",
                    "buckets": [
                        {
                            "test_run_ids": ["test-value"],
                            "title": "test-value",
                            "reason": "test-value",
                            "status": "pending",
                        }
                    ],
                }
            ],
            "test_runs": [
                {
                    "test_run_id": "test-value",
                    "test_info": {
                        "dynamic_variables": {"key": {}},
                        "environment": "test-value",
                        "success_condition": "test-value",
                        "type": "llm",
                    },
                    "test_invocation_id": "test-value",
                    "agent_id": "test-value",
                    "branch_id": "test-value",
                    "version_id": "test-value",
                    "ran_against_draft": True,
                    "workflow_node_id": "test-value",
                    "status": "pending",
                    "agent_responses": [
                        {
                            "role": "user",
                            "message": "test-value",
                            "llm_override": "test-value",
                            "producing_llm": "test-value",
                            "time_in_call_secs": 1,
                            "interrupted": True,
                            "ignored_as_backchannel": True,
                            "original_message": "test-value",
                            "source_event_id": 1,
                            "used_static_kb_document_ids": ["test-value"],
                            "user_identifier": "test-value",
                            "id": "test-value",
                            "created_at_unix_ms": 1,
                        }
                    ],
                    "triggered_guardrails": [
                        {"guardrail_type": "custom", "guardrail_name": "test-value"}
                    ],
                    "test_id": "test-value",
                    "test_name": "test-value",
                    "condition_result": {"result": "success"},
                    "last_updated_at_unix": 1,
                    "metadata": {
                        "workspace_id": "test-value",
                        "test_name": "test-value",
                        "ran_by_user_email": "test-value",
                    },
                    "root_folder_id": "test-value",
                    "root_folder_name": "test-value",
                    "environment": "test-value",
                    "credits_used": 1,
                    "charging": {
                        "dev_discount": True,
                        "is_burst": True,
                        "tier": "test-value",
                        "llm_price": 1,
                        "llm_charge": 1,
                        "call_charge": 1,
                        "platform_charge": 1,
                        "platform_price": 1,
                        "free_minutes_consumed": 1,
                        "free_llm_dollars_consumed": 1,
                        "voice_surcharge_charge": 1,
                    },
                }
            ],
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents

    result = service.run_tests(
        agent_id="test-value",
        name="test-value",
        tests=[
            {
                "test_id": "test-value",
                "workflow_node_id": "test-value",
                "root_folder_id": "test-value",
                "root_folder_name": "test-value",
            }
        ],
        agent_config_override={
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
        },
        branch_id="test-value",
        repeat_count=1,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/agents/test-value/run-tests"
    assert captured.json_body == {
        "name": "test-value",
        "tests": [
            {
                "test_id": "test-value",
                "workflow_node_id": "test-value",
                "root_folder_id": "test-value",
                "root_folder_name": "test-value",
            }
        ],
        "agent_config_override": {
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
        },
        "branch_id": "test-value",
        "repeat_count": 1,
    }
    assert result is not None


def test_rag_index_overview_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "total_used_bytes": 1,
            "total_max_bytes": 1,
            "models": [{"model": "e5_mistral_7b_instruct", "used_bytes": 1}],
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents

    result = service.rag_index_overview()

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/knowledge-base/rag-index"
    assert result is not None


def test_get_document_rag_indexes_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "indexes": [
                {
                    "id": "test-value",
                    "model": "e5_mistral_7b_instruct",
                    "status": "new",
                    "progress_percentage": 1,
                    "document_model_index_usage": {"used_bytes": 1},
                }
            ]
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents

    result = service.get_document_rag_indexes(documentation_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/knowledge-base/test-value/rag-index"
    assert result is not None


def test_delete_document_rag_index_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "model": "e5_mistral_7b_instruct",
            "status": "new",
            "progress_percentage": 1,
            "document_model_index_usage": {"used_bytes": 1},
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents

    result = service.delete_document_rag_index(
        documentation_id="test-value", rag_index_id="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert captured.path == "/v1/convai/knowledge-base/test-value/rag-index/test-value"
    assert result is not None
