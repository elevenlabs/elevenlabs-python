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
EXPECTED_REQUEST_TESTS = 5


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


def test_list_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "meta": {"total": 1, "page": 1, "page_size": 1},
            "results": [
                {
                    "id": "test-value",
                    "name": "test-value",
                    "agent_id": "test-value",
                    "branch_id": "test-value",
                    "version_id": "test-value",
                    "ran_against_draft": True,
                    "runs_diverged_from_version": True,
                    "created_at_unix_secs": 1,
                    "test_run_count": 1,
                    "passed_count": 1,
                    "failed_count": 1,
                    "pending_count": 1,
                    "cancelled_count": 1,
                    "title": "test-value",
                    "access_info": {
                        "is_creator": True,
                        "creator_name": "test-value",
                        "creator_email": "test-value",
                        "role": "admin",
                    },
                    "repeat_count": 1,
                    "cancelled": True,
                    "credits_used": 1,
                    "total_price": 1,
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.tests.invocations

    result = service.list(
        agent_id="test-value",
        branch_id="test-value",
        created_by_user_id="test-value",
        test_id="test-value",
        start_time=1,
        end_time=1,
        version_id="test-value",
        page_size=1,
        search="test-value",
        cursor="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/test-invocations"
    assert captured.query.get("agent_id") == ["test-value"]
    assert captured.query.get("branch_id") == ["test-value"]
    assert captured.query.get("created_by_user_id") == ["test-value"]
    assert captured.query.get("test_id") == ["test-value"]
    assert captured.query.get("start_time") == ["1"]
    assert captured.query.get("end_time") == ["1"]
    assert captured.query.get("version_id") == ["test-value"]
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("search") == ["test-value"]
    assert captured.query.get("cursor") == ["test-value"]
    assert result is not None


def test_get_sends_real_wire_request(transport):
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
    service = BaseElevenLabs(base_url=BASE_URL).agents.tests.invocations

    result = service.get(test_invocation_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/test-invocations/test-value"
    assert result is not None


def test_update_sends_real_wire_request(transport):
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
    service = BaseElevenLabs(base_url=BASE_URL).agents.tests.invocations

    result = service.update(test_invocation_id="test-value", name="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PATCH"
    assert captured.path == "/v1/convai/test-invocations/test-value"
    assert captured.json_body == {"name": "test-value"}
    assert result is not None


def test_cancel_sends_real_wire_request(transport):
    stub = transport(204, None, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.tests.invocations

    service.cancel(test_invocation_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/test-invocations/test-value/cancel"


def test_resubmit_sends_real_wire_request(transport):
    stub = transport(200, {}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.tests.invocations

    result = service.resubmit(
        test_invocation_id="test-value",
        test_run_ids=["test-value"],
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
        agent_id="test-value",
        branch_id="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/test-invocations/test-value/resubmit"
    assert captured.json_body == {
        "test_run_ids": ["test-value"],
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
        "agent_id": "test-value",
        "branch_id": "test-value",
    }
    assert result is not None
