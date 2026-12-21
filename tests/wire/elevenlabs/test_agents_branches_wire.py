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
EXPECTED_REQUEST_TESTS = 9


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
                    "description": "test-value",
                    "created_at": 1,
                    "last_committed_at": 1,
                    "is_archived": True,
                    "protection_status": "writer_perms_required",
                    "auto_rebase": True,
                    "sync_status": {"branch_id": "test-value"},
                    "access_info": {
                        "is_creator": True,
                        "creator_name": "test-value",
                        "creator_email": "test-value",
                        "role": "admin",
                    },
                    "current_live_percentage": 1,
                    "parent_branch_id": "test-value",
                    "base_branch_id": "test-value",
                    "draft_exists": True,
                    "draft_created_at": 1,
                    "draft_is_behind_tip": True,
                    "calls_7d": 1,
                    "commits_ahead": 1,
                    "commits_behind": 1,
                    "merged_into_branch_id": "test-value",
                }
            ],
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.branches

    result = service.list(
        agent_id="test-value",
        include_archived=True,
        limit=100,
        page=1,
        include_commit_status=True,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/agents/test-value/branches"
    assert captured.query.get("include_archived") == ["true"]
    assert captured.query.get("limit") == ["100"]
    assert captured.query.get("page") == ["1"]
    assert captured.query.get("include_commit_status") == ["true"]
    assert result is not None


def test_create_sends_real_wire_request(transport):
    stub = transport(
        200,
        {"created_branch_id": "test-value", "created_version_id": "test-value"},
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.branches

    result = service.create(
        agent_id="test-value",
        parent_version_id="test-value",
        name="test-value",
        description="test-value",
        conversation_config={"key": {}},
        platform_settings={"key": {}},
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
        include_draft=True,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/agents/test-value/branches"
    assert captured.json_body == {
        "parent_version_id": "test-value",
        "name": "test-value",
        "description": "test-value",
        "conversation_config": {"key": {}},
        "platform_settings": {"key": {}},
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
        "include_draft": True,
    }
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "name": "test-value",
            "agent_id": "test-value",
            "description": "test-value",
            "created_at": 1,
            "last_committed_at": 1,
            "is_archived": True,
            "protection_status": "writer_perms_required",
            "auto_rebase": True,
            "sync_status": {
                "branch_id": "test-value",
                "last_attempt": {"outcome": "succeeded", "attempted_at": 1},
            },
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
            "current_live_percentage": 1,
            "parent_branch": {"id": "test-value", "name": "test-value"},
            "most_recent_versions": [
                {
                    "id": "test-value",
                    "agent_id": "test-value",
                    "branch_id": "test-value",
                    "version_description": "test-value",
                    "seq_no_in_branch": 1,
                    "time_committed_secs": 1,
                    "parents": {
                        "in_branch_parent_id": "test-value",
                        "out_of_branch_parent_id": "test-value",
                        "merged_into_branch_id": "test-value",
                        "merged_from_branch_id": "test-value",
                        "merged_from_version_id": "test-value",
                        "rebased_from_version_id": "test-value",
                    },
                    "access_info": {
                        "is_creator": True,
                        "creator_name": "test-value",
                        "creator_email": "test-value",
                        "role": "admin",
                    },
                    "merged_authors": [
                        {
                            "is_creator": True,
                            "creator_name": "test-value",
                            "creator_email": "test-value",
                            "role": "admin",
                        }
                    ],
                }
            ],
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.branches

    result = service.get(agent_id="test-value", branch_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/agents/test-value/branches/test-value"
    assert result is not None


def test_update_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "name": "test-value",
            "agent_id": "test-value",
            "description": "test-value",
            "created_at": 1,
            "last_committed_at": 1,
            "is_archived": True,
            "protection_status": "writer_perms_required",
            "auto_rebase": True,
            "sync_status": {
                "branch_id": "test-value",
                "last_attempt": {"outcome": "succeeded", "attempted_at": 1},
            },
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
            "current_live_percentage": 1,
            "parent_branch": {"id": "test-value", "name": "test-value"},
            "most_recent_versions": [
                {
                    "id": "test-value",
                    "agent_id": "test-value",
                    "branch_id": "test-value",
                    "version_description": "test-value",
                    "seq_no_in_branch": 1,
                    "time_committed_secs": 1,
                    "parents": {
                        "in_branch_parent_id": "test-value",
                        "out_of_branch_parent_id": "test-value",
                        "merged_into_branch_id": "test-value",
                        "merged_from_branch_id": "test-value",
                        "merged_from_version_id": "test-value",
                        "rebased_from_version_id": "test-value",
                    },
                    "access_info": {
                        "is_creator": True,
                        "creator_name": "test-value",
                        "creator_email": "test-value",
                        "role": "admin",
                    },
                    "merged_authors": [
                        {
                            "is_creator": True,
                            "creator_name": "test-value",
                            "creator_email": "test-value",
                            "role": "admin",
                        }
                    ],
                }
            ],
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.branches

    result = service.update(
        agent_id="test-value",
        branch_id="test-value",
        name="test-value",
        description="test-value",
        is_archived=True,
        protection_status="writer_perms_required",
        auto_rebase=True,
        sync_branch_id="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PATCH"
    assert captured.path == "/v1/convai/agents/test-value/branches/test-value"
    assert captured.json_body == {
        "name": "test-value",
        "description": "test-value",
        "is_archived": True,
        "protection_status": "writer_perms_required",
        "auto_rebase": True,
        "sync_branch_id": "test-value",
    }
    assert result is not None


def test_preview_merge_sends_real_wire_request(transport):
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
            "overridden_fields": ["test-value"],
            "conflicts": [
                {
                    "path": "test-value",
                    "section": "conversation_config",
                    "base_value": {},
                    "source_value": {},
                    "target_value": {},
                    "id": "test-value",
                    "accepts_custom_value": True,
                }
            ],
            "source_identical_to_target": True,
            "source_tip_version_id": "test-value",
            "target_tip_version_id": "test-value",
            "merge_error": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.branches

    result = service.preview_merge(
        agent_id="test-value",
        source_branch_id="test-value",
        target_branch_id="test-value",
        force=True,
        include_procedure_generated_workflow_elements=True,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert (
        captured.path
        == "/v1/convai/agents/test-value/branches/test-value/merge-preview"
    )
    assert captured.query.get("target_branch_id") == ["test-value"]
    assert captured.query.get("force") == ["true"]
    assert captured.query.get("include_procedure_generated_workflow_elements") == [
        "true"
    ]
    assert result is not None


def test_merge_sends_real_wire_request(transport):
    stub = transport(200, {}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.branches

    result = service.merge(
        agent_id="test-value",
        source_branch_id="test-value",
        target_branch_id="test-value",
        archive_source_branch=True,
        force=True,
        conflict_resolutions=[
            {
                "conflict_id": "test-value",
                "choice": "source",
                "custom_value": "test-value",
            }
        ],
        source_tip_id="test-value",
        target_tip_id="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/agents/test-value/branches/test-value/merge"
    assert captured.query.get("target_branch_id") == ["test-value"]
    assert captured.json_body == {
        "archive_source_branch": True,
        "force": True,
        "conflict_resolutions": [
            {
                "conflict_id": "test-value",
                "choice": "source",
                "custom_value": "test-value",
            }
        ],
        "source_tip_id": "test-value",
        "target_tip_id": "test-value",
    }
    assert result is not None


def test_preview_rebase_sends_real_wire_request(transport):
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
            "overridden_fields": ["test-value"],
            "conflicts": [
                {
                    "path": "test-value",
                    "section": "conversation_config",
                    "base_value": {},
                    "source_value": {},
                    "target_value": {},
                    "id": "test-value",
                    "accepts_custom_value": True,
                }
            ],
            "source_identical_to_target": True,
            "source_tip_version_id": "test-value",
            "target_tip_version_id": "test-value",
            "merge_error": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.branches

    result = service.preview_rebase(
        agent_id="test-value",
        branch_id="test-value",
        source_branch_id="test-value",
        include_procedure_generated_workflow_elements=True,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert (
        captured.path
        == "/v1/convai/agents/test-value/branches/test-value/rebase-preview"
    )
    assert captured.query.get("source_branch_id") == ["test-value"]
    assert captured.query.get("include_procedure_generated_workflow_elements") == [
        "true"
    ]
    assert result is not None


def test_rebase_sends_real_wire_request(transport):
    stub = transport(200, {}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.branches

    result = service.rebase(
        agent_id="test-value",
        branch_id="test-value",
        source_branch_id="test-value",
        conflict_resolutions=[
            {
                "conflict_id": "test-value",
                "choice": "source",
                "custom_value": "test-value",
            }
        ],
        branch_tip_id="test-value",
        source_tip_id="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/agents/test-value/branches/test-value/rebase"
    assert captured.query.get("source_branch_id") == ["test-value"]
    assert captured.json_body == {
        "conflict_resolutions": [
            {
                "conflict_id": "test-value",
                "choice": "source",
                "custom_value": "test-value",
            }
        ],
        "branch_tip_id": "test-value",
        "source_tip_id": "test-value",
    }
    assert result is not None


def test_revert_sends_real_wire_request(transport):
    stub = transport(200, {}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.branches

    result = service.revert(
        agent_id="test-value",
        branch_id="test-value",
        version_id="test-value",
        expected_tip_version_id="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/agents/test-value/branches/test-value/revert"
    assert captured.json_body == {
        "version_id": "test-value",
        "expected_tip_version_id": "test-value",
    }
    assert result is not None
