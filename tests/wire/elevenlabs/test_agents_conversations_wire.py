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
EXPECTED_REQUEST_TESTS = 12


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


def test_get_signed_url_sends_real_wire_request(transport):
    stub = transport(200, {"signed_url": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.conversations

    result = service.get_signed_url(
        agent_id="test-value",
        include_conversation_id=True,
        branch_id="test-value",
        version_id="test-value",
        environment="test-value",
        debug_events_request=True,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/conversation/get-signed-url"
    assert captured.query.get("agent_id") == ["test-value"]
    assert captured.query.get("include_conversation_id") == ["true"]
    assert captured.query.get("branch_id") == ["test-value"]
    assert captured.query.get("version_id") == ["test-value"]
    assert captured.query.get("environment") == ["test-value"]
    assert captured.query.get("debug_events_request") == ["true"]
    assert result is not None


def test_get_webrtc_token_sends_real_wire_request(transport):
    stub = transport(
        200,
        {"token": "test-value", "conversation_id": "test-value"},
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.conversations

    result = service.get_webrtc_token(
        agent_id="test-value",
        participant_name="test-value",
        branch_id="test-value",
        version_id="test-value",
        environment="test-value",
        debug_events_request=True,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/conversation/token"
    assert captured.query.get("agent_id") == ["test-value"]
    assert captured.query.get("participant_name") == ["test-value"]
    assert captured.query.get("branch_id") == ["test-value"]
    assert captured.query.get("version_id") == ["test-value"]
    assert captured.query.get("environment") == ["test-value"]
    assert captured.query.get("debug_events_request") == ["true"]
    assert result is not None


def test_list_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "conversations": [
                {
                    "agent_id": "test-value",
                    "branch_id": "test-value",
                    "version_id": "test-value",
                    "agent_name": "test-value",
                    "conversation_id": "test-value",
                    "start_time_unix_secs": 1,
                    "call_duration_secs": 1,
                    "cost": 1,
                    "cost_fiat": 1,
                    "message_count": 1,
                    "user_message_count": 1,
                    "agent_message_count": 1,
                    "status": "initiated",
                    "termination_reason": "test-value",
                    "call_successful": "success",
                    "call_success_score": 1,
                    "transcript_summary": "test-value",
                    "call_summary_title": "test-value",
                    "main_language": "test-value",
                    "conversation_initiation_source": "unknown",
                    "tool_names": ["test-value"],
                    "direction": "inbound",
                    "user_phone_number": "test-value",
                    "agent_phone_number": "test-value",
                    "rating": 1,
                    "sentiment_analysis": {
                        "overall_label": "positive",
                        "overall_sentiment_score": -1,
                        "overall_frustration_score": 0,
                        "min_user_sentiment_score": -1,
                        "max_user_frustration_score": 0,
                        "num_scored_user_turns": 0,
                    },
                    "data_collection_results": {"key": {}},
                    "evaluation_criteria_results": {
                        "key": {"result": "success", "score": 1, "max_score": 1}
                    },
                    "tag_ids": ["test-value"],
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.conversations

    result = service.list(
        cursor="test-value",
        agent_id="test-value",
        visited_agent_ids=["test-value"],
        visited_agent_branch_ids=["test-value"],
        triggered_procedure_ids=["test-value"],
        call_successful="success",
        call_start_before_unix=1,
        call_start_after_unix=1,
        call_duration_min_secs=1,
        call_duration_max_secs=1,
        rating_max=1,
        rating_min=1,
        has_feedback_comment=True,
        user_id="test-value",
        evaluation_params=["test-value"],
        data_collection_params=["test-value"],
        dynamic_variable_params=["test-value"],
        data_collection_filter="test-value",
        dynamic_variable_filter="test-value",
        data_collection_ids=["test-value"],
        evaluation_criteria_ids=["test-value"],
        tool_names=["test-value"],
        tool_names_successful=["test-value"],
        tool_names_errored=["test-value"],
        tool_ids=["test-value"],
        tool_ids_successful=["test-value"],
        tool_ids_errored=["test-value"],
        include_invalid_tool_calls=True,
        main_languages=["test-value"],
        phone_number_ids=["test-value"],
        whatsapp_phone_number_ids=["test-value"],
        page_size=1,
        summary_mode="exclude",
        search="test-value",
        conversation_initiation_source="unknown",
        text_only=True,
        conversation_product_type="agents",
        branch_id="test-value",
        version_id="test-value",
        parent_conversation_id="test-value",
        topic_ids=["test-value"],
        exclude_statuses=["initiated"],
        tag_ids=["test-value"],
        workflow_node_entered_id="test-value",
        termination_reasons=["test-value"],
        guardrail_types=["custom"],
        custom_guardrail_names=["test-value"],
        sort_direction="asc",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/conversations"
    assert captured.query.get("cursor") == ["test-value"]
    assert captured.query.get("agent_id") == ["test-value"]
    assert captured.query.get("visited_agent_ids") == ["test-value"]
    assert captured.query.get("visited_agent_branch_ids") == ["test-value"]
    assert captured.query.get("triggered_procedure_ids") == ["test-value"]
    assert captured.query.get("call_successful") == ["success"]
    assert captured.query.get("call_start_before_unix") == ["1"]
    assert captured.query.get("call_start_after_unix") == ["1"]
    assert captured.query.get("call_duration_min_secs") == ["1"]
    assert captured.query.get("call_duration_max_secs") == ["1"]
    assert captured.query.get("rating_max") == ["1"]
    assert captured.query.get("rating_min") == ["1"]
    assert captured.query.get("has_feedback_comment") == ["true"]
    assert captured.query.get("user_id") == ["test-value"]
    assert captured.query.get("evaluation_params") == ["test-value"]
    assert captured.query.get("data_collection_params") == ["test-value"]
    assert captured.query.get("dynamic_variable_params") == ["test-value"]
    assert captured.query.get("data_collection_filter") == ["test-value"]
    assert captured.query.get("dynamic_variable_filter") == ["test-value"]
    assert captured.query.get("data_collection_ids") == ["test-value"]
    assert captured.query.get("evaluation_criteria_ids") == ["test-value"]
    assert captured.query.get("tool_names") == ["test-value"]
    assert captured.query.get("tool_names_successful") == ["test-value"]
    assert captured.query.get("tool_names_errored") == ["test-value"]
    assert captured.query.get("tool_ids") == ["test-value"]
    assert captured.query.get("tool_ids_successful") == ["test-value"]
    assert captured.query.get("tool_ids_errored") == ["test-value"]
    assert captured.query.get("include_invalid_tool_calls") == ["true"]
    assert captured.query.get("main_languages") == ["test-value"]
    assert captured.query.get("phone_number_ids") == ["test-value"]
    assert captured.query.get("whatsapp_phone_number_ids") == ["test-value"]
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("summary_mode") == ["exclude"]
    assert captured.query.get("search") == ["test-value"]
    assert captured.query.get("conversation_initiation_source") == ["unknown"]
    assert captured.query.get("text_only") == ["true"]
    assert captured.query.get("conversation_product_type") == ["agents"]
    assert captured.query.get("branch_id") == ["test-value"]
    assert captured.query.get("version_id") == ["test-value"]
    assert captured.query.get("parent_conversation_id") == ["test-value"]
    assert captured.query.get("topic_ids") == ["test-value"]
    assert captured.query.get("exclude_statuses") == ["initiated"]
    assert captured.query.get("tag_ids") == ["test-value"]
    assert captured.query.get("workflow_node_entered_id") == ["test-value"]
    assert captured.query.get("termination_reasons") == ["test-value"]
    assert captured.query.get("guardrail_types") == ["custom"]
    assert captured.query.get("custom_guardrail_names") == ["test-value"]
    assert captured.query.get("sort_direction") == ["asc"]
    assert result is not None


def test_create_sends_real_wire_request(transport):
    stub = transport(200, {"conversation_id": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.conversations

    result = service.create(
        agent={
            "type": "persisted",
            "agent_id": "test-value",
            "branch_id": "test-value",
            "overrides": {
                "prompt": "test-value",
                "llm": "gpt-4o-mini",
                "language": "test-value",
                "tool_ids": ["test-value"],
                "native_mcp_server_ids": ["test-value"],
                "knowledge_base_ids": ["test-value"],
                "procedure_ids": ["test-value"],
                "custom_llm_extra_body": {"key": {}},
            },
        },
        environment="test-value",
        user_id="test-value",
        dynamic_variables={"key": {}},
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/conversations"
    assert captured.json_body == {
        "agent": {
            "type": "persisted",
            "agent_id": "test-value",
            "branch_id": "test-value",
            "overrides": {
                "prompt": "test-value",
                "llm": "gpt-4o-mini",
                "language": "test-value",
                "tool_ids": ["test-value"],
                "native_mcp_server_ids": ["test-value"],
                "knowledge_base_ids": ["test-value"],
                "procedure_ids": ["test-value"],
                "custom_llm_extra_body": {"key": {}},
            },
        },
        "environment": "test-value",
        "user_id": "test-value",
        "dynamic_variables": {"key": {}},
    }
    assert result is not None


def test_resolve_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "agent_id": "test-value",
            "agent_name": "test-value",
            "conversation_product": "test-value",
            "status": "initiated",
            "user_id": "test-value",
            "branch_id": "test-value",
            "version_id": "test-value",
            "metadata": {
                "start_time_unix_secs": 1,
                "accepted_time_unix_secs": 1,
                "call_duration_secs": 1,
                "queue_wait_secs": 1,
                "cost": 1,
                "deletion_settings": {
                    "deletion_time_unix_secs": 1,
                    "deleted_logs_at_time_unix_secs": 1,
                    "deleted_audio_at_time_unix_secs": 1,
                    "deleted_transcript_at_time_unix_secs": 1,
                    "delete_transcript_and_pii": True,
                    "delete_audio": True,
                },
                "feedback": {
                    "likes": 1,
                    "dislikes": 1,
                    "rating": 1,
                    "comment": "test-value",
                },
                "authorization_method": "invalid",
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
                "phone_call": {
                    "direction": "inbound",
                    "phone_number_id": "test-value",
                    "agent_number": "test-value",
                    "external_number": "test-value",
                    "type": "twilio",
                    "stream_sid": "test-value",
                    "call_sid": "test-value",
                },
                "batch_call": {
                    "batch_call_id": "test-value",
                    "batch_call_recipient_id": "test-value",
                },
                "campaign": {
                    "campaign_id": "test-value",
                    "campaign_lead_id": "test-value",
                    "cold_attempt": 1,
                },
                "termination_reason": "test-value",
                "error": {"code": 1, "reason": "test-value"},
                "warnings": ["test-value"],
                "main_language": "test-value",
                "rag_usage": {"usage_count": 1, "embedding_model": "test-value"},
                "text_only": True,
                "features_usage": {
                    "pii_zrm_workspace": True,
                    "pii_zrm_agent": True,
                    "is_livekit": True,
                },
                "eleven_assistant": {"is_eleven_assistant": True},
                "initiator_id": "test-value",
                "conversation_initiation_source": "unknown",
                "conversation_initiation_source_version": "test-value",
                "timezone": "test-value",
                "async_metadata": {
                    "delivery_status": "pending",
                    "delivery_timestamp": 1,
                    "delivery_error": "test-value",
                    "external_system": "test-value",
                    "external_id": "test-value",
                    "external_link": "test-value",
                    "retry_count": 1,
                    "last_retry_timestamp": 1,
                    "last_processed_external_message_id": "test-value",
                    "integration_trigger_id": "test-value",
                },
                "whatsapp": {
                    "whatsapp_phone_number_id": "test-value",
                    "whatsapp_user_id": "test-value",
                    "awaiting_first_user_message": True,
                    "customer_phone_number": "test-value",
                },
                "sms": {
                    "direction": "inbound",
                    "phone_number_id": "test-value",
                    "sms_user_phone_number": "test-value",
                    "agent_phone_number": "test-value",
                },
                "agent_created_from": "cli",
                "agent_last_updated_from": "cli",
                "voice_rewards": [{"voice_id": "test-value", "reward_usd_cents": 1}],
                "post_call_webhooks": {
                    "key": {
                        "status": "delivered",
                        "reason": "not_configured",
                        "http_status_code": 1,
                        "webhook_id": "test-value",
                        "attempts": 1,
                        "updated_at_unix_secs": 1,
                    }
                },
                "cost_fiat": 1,
            },
            "analysis": {
                "evaluation_criteria_results": {
                    "key": {
                        "criteria_id": "test-value",
                        "name": "test-value",
                        "result": "success",
                        "rationale": "test-value",
                        "score": 1,
                        "max_score": 1,
                        "weight": 1,
                    }
                },
                "data_collection_results": {
                    "key": {
                        "data_collection_id": "test-value",
                        "name": "test-value",
                        "value": {},
                        "rationale": "test-value",
                    }
                },
                "evaluation_criteria_results_list": [
                    {
                        "criteria_id": "test-value",
                        "name": "test-value",
                        "result": "success",
                        "rationale": "test-value",
                        "score": 1,
                        "max_score": 1,
                        "weight": 1,
                    }
                ],
                "data_collection_results_list": [
                    {
                        "data_collection_id": "test-value",
                        "name": "test-value",
                        "value": {},
                        "rationale": "test-value",
                    }
                ],
                "call_successful": "success",
                "call_success_score": 1,
                "transcript_summary": "test-value",
                "call_summary_title": "test-value",
                "scoped": [
                    {
                        "scope": "conversation",
                        "source_agent_id": "test-value",
                        "source_branch_id": "test-value",
                        "successful": "success",
                        "success_score": 1,
                    }
                ],
            },
            "user_message_count": 1,
            "agent_message_count": 1,
            "visited_agents": [{"agent_id": "test-value", "branch_id": "test-value"}],
            "conversation_initiation_client_data": {
                "conversation_config_override": {},
                "custom_llm_extra_body": {"key": {}},
                "user_id": "test-value",
                "source_info": {"version": "test-value"},
                "branch_id": "test-value",
                "environment": "test-value",
                "starting_workflow_node_id": "test-value",
                "procedure_ids": ["test-value"],
                "start_procedure_ids": ["test-value"],
                "dynamic_variables": {"key": {}},
            },
            "environment": "test-value",
            "conversation_id": "test-value",
            "has_audio": True,
            "has_user_audio": True,
            "has_response_audio": True,
            "has_auxiliary_audio": True,
            "transcript": [
                {
                    "role": "user",
                    "agent_metadata": {
                        "agent_id": "test-value",
                        "branch_id": "test-value",
                        "workflow_node_id": "test-value",
                        "version_id": "test-value",
                    },
                    "message": "test-value",
                    "multivoice_message": {
                        "parts": [
                            {
                                "text": "test-value",
                                "voice_label": "test-value",
                                "time_in_call_secs": 1,
                            }
                        ]
                    },
                    "tool_calls": [
                        {
                            "request_id": "test-value",
                            "tool_name": "test-value",
                            "tool_id": "test-value",
                            "params_as_json": "test-value",
                            "tool_has_been_called": True,
                        }
                    ],
                    "tool_results": [
                        {
                            "request_id": "test-value",
                            "tool_name": "test-value",
                            "tool_id": "test-value",
                            "result_value": "test-value",
                            "is_error": True,
                            "is_blocked": True,
                            "tool_has_been_called": True,
                            "tool_latency_secs": 1,
                            "error_type": "test-value",
                            "raw_error_message": "test-value",
                        }
                    ],
                    "feedback": {"score": "like", "time_in_call_secs": 1},
                    "llm_override": "test-value",
                    "producing_llm": "test-value",
                    "time_in_call_secs": 1,
                    "conversation_turn_metrics": {
                        "convai_asr_provider": "test-value",
                        "convai_tts_model": "test-value",
                        "convai_tts_cascade": "test-value",
                        "voice_id": "test-value",
                        "language": "test-value",
                    },
                    "rag_retrieval_info": {
                        "chunks": [
                            {
                                "document_id": "test-value",
                                "chunk_id": "test-value",
                                "vector_distance": 1,
                            }
                        ],
                        "embedding_model": "e5_mistral_7b_instruct",
                        "retrieval_query": "test-value",
                        "rag_latency_secs": 1,
                        "used_chunk_ids": ["test-value"],
                    },
                    "llm_usage": {},
                    "interrupted": True,
                    "ignored_as_backchannel": True,
                    "platform_event": "user_turn_timeout",
                    "original_message": "test-value",
                    "reasoning": [{"summary": "test-value", "provider_redact": True}],
                    "source_medium": "audio",
                    "source_event_id": 1,
                    "used_static_kb_document_ids": ["test-value"],
                    "user_identifier": "test-value",
                    "id": "test-value",
                    "created_at_unix_ms": 1,
                    "triggered_guardrails": [
                        {"guardrail_type": "custom", "guardrail_name": "test-value"}
                    ],
                    "file_input": {
                        "file_id": "test-value",
                        "original_filename": "test-value",
                        "mime_type": "test-value",
                        "file_url": "test-value",
                    },
                    "file_inputs": [
                        {
                            "file_id": "test-value",
                            "original_filename": "test-value",
                            "mime_type": "test-value",
                            "file_url": "test-value",
                        }
                    ],
                    "contextual_update_info": {
                        "context_id": "test-value",
                        "is_superseded": True,
                    },
                    "reasoned": True,
                }
            ],
            "tag_ids": ["test-value"],
            "otlp_traces": {"key": {}},
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.conversations

    result = service.resolve(agent_id="test-value", reference="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/conversations/resolve"
    assert captured.query.get("agent_id") == ["test-value"]
    assert captured.query.get("reference") == ["test-value"]
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "agent_id": "test-value",
            "agent_name": "test-value",
            "conversation_product": "test-value",
            "status": "initiated",
            "user_id": "test-value",
            "branch_id": "test-value",
            "version_id": "test-value",
            "metadata": {
                "start_time_unix_secs": 1,
                "accepted_time_unix_secs": 1,
                "call_duration_secs": 1,
                "queue_wait_secs": 1,
                "cost": 1,
                "deletion_settings": {
                    "deletion_time_unix_secs": 1,
                    "deleted_logs_at_time_unix_secs": 1,
                    "deleted_audio_at_time_unix_secs": 1,
                    "deleted_transcript_at_time_unix_secs": 1,
                    "delete_transcript_and_pii": True,
                    "delete_audio": True,
                },
                "feedback": {
                    "likes": 1,
                    "dislikes": 1,
                    "rating": 1,
                    "comment": "test-value",
                },
                "authorization_method": "invalid",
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
                "phone_call": {
                    "direction": "inbound",
                    "phone_number_id": "test-value",
                    "agent_number": "test-value",
                    "external_number": "test-value",
                    "type": "twilio",
                    "stream_sid": "test-value",
                    "call_sid": "test-value",
                },
                "batch_call": {
                    "batch_call_id": "test-value",
                    "batch_call_recipient_id": "test-value",
                },
                "campaign": {
                    "campaign_id": "test-value",
                    "campaign_lead_id": "test-value",
                    "cold_attempt": 1,
                },
                "termination_reason": "test-value",
                "error": {"code": 1, "reason": "test-value"},
                "warnings": ["test-value"],
                "main_language": "test-value",
                "rag_usage": {"usage_count": 1, "embedding_model": "test-value"},
                "text_only": True,
                "features_usage": {
                    "pii_zrm_workspace": True,
                    "pii_zrm_agent": True,
                    "is_livekit": True,
                },
                "eleven_assistant": {"is_eleven_assistant": True},
                "initiator_id": "test-value",
                "conversation_initiation_source": "unknown",
                "conversation_initiation_source_version": "test-value",
                "timezone": "test-value",
                "async_metadata": {
                    "delivery_status": "pending",
                    "delivery_timestamp": 1,
                    "delivery_error": "test-value",
                    "external_system": "test-value",
                    "external_id": "test-value",
                    "external_link": "test-value",
                    "retry_count": 1,
                    "last_retry_timestamp": 1,
                    "last_processed_external_message_id": "test-value",
                    "integration_trigger_id": "test-value",
                },
                "whatsapp": {
                    "whatsapp_phone_number_id": "test-value",
                    "whatsapp_user_id": "test-value",
                    "awaiting_first_user_message": True,
                    "customer_phone_number": "test-value",
                },
                "sms": {
                    "direction": "inbound",
                    "phone_number_id": "test-value",
                    "sms_user_phone_number": "test-value",
                    "agent_phone_number": "test-value",
                },
                "agent_created_from": "cli",
                "agent_last_updated_from": "cli",
                "voice_rewards": [{"voice_id": "test-value", "reward_usd_cents": 1}],
                "post_call_webhooks": {
                    "key": {
                        "status": "delivered",
                        "reason": "not_configured",
                        "http_status_code": 1,
                        "webhook_id": "test-value",
                        "attempts": 1,
                        "updated_at_unix_secs": 1,
                    }
                },
                "cost_fiat": 1,
            },
            "analysis": {
                "evaluation_criteria_results": {
                    "key": {
                        "criteria_id": "test-value",
                        "name": "test-value",
                        "result": "success",
                        "rationale": "test-value",
                        "score": 1,
                        "max_score": 1,
                        "weight": 1,
                    }
                },
                "data_collection_results": {
                    "key": {
                        "data_collection_id": "test-value",
                        "name": "test-value",
                        "value": {},
                        "rationale": "test-value",
                    }
                },
                "evaluation_criteria_results_list": [
                    {
                        "criteria_id": "test-value",
                        "name": "test-value",
                        "result": "success",
                        "rationale": "test-value",
                        "score": 1,
                        "max_score": 1,
                        "weight": 1,
                    }
                ],
                "data_collection_results_list": [
                    {
                        "data_collection_id": "test-value",
                        "name": "test-value",
                        "value": {},
                        "rationale": "test-value",
                    }
                ],
                "call_successful": "success",
                "call_success_score": 1,
                "transcript_summary": "test-value",
                "call_summary_title": "test-value",
                "scoped": [
                    {
                        "scope": "conversation",
                        "source_agent_id": "test-value",
                        "source_branch_id": "test-value",
                        "successful": "success",
                        "success_score": 1,
                    }
                ],
            },
            "user_message_count": 1,
            "agent_message_count": 1,
            "visited_agents": [{"agent_id": "test-value", "branch_id": "test-value"}],
            "conversation_initiation_client_data": {
                "conversation_config_override": {},
                "custom_llm_extra_body": {"key": {}},
                "user_id": "test-value",
                "source_info": {"version": "test-value"},
                "branch_id": "test-value",
                "environment": "test-value",
                "starting_workflow_node_id": "test-value",
                "procedure_ids": ["test-value"],
                "start_procedure_ids": ["test-value"],
                "dynamic_variables": {"key": {}},
            },
            "environment": "test-value",
            "conversation_id": "test-value",
            "has_audio": True,
            "has_user_audio": True,
            "has_response_audio": True,
            "has_auxiliary_audio": True,
            "transcript": [
                {
                    "role": "user",
                    "agent_metadata": {
                        "agent_id": "test-value",
                        "branch_id": "test-value",
                        "workflow_node_id": "test-value",
                        "version_id": "test-value",
                    },
                    "message": "test-value",
                    "multivoice_message": {
                        "parts": [
                            {
                                "text": "test-value",
                                "voice_label": "test-value",
                                "time_in_call_secs": 1,
                            }
                        ]
                    },
                    "tool_calls": [
                        {
                            "request_id": "test-value",
                            "tool_name": "test-value",
                            "tool_id": "test-value",
                            "params_as_json": "test-value",
                            "tool_has_been_called": True,
                        }
                    ],
                    "tool_results": [
                        {
                            "request_id": "test-value",
                            "tool_name": "test-value",
                            "tool_id": "test-value",
                            "result_value": "test-value",
                            "is_error": True,
                            "is_blocked": True,
                            "tool_has_been_called": True,
                            "tool_latency_secs": 1,
                            "error_type": "test-value",
                            "raw_error_message": "test-value",
                        }
                    ],
                    "feedback": {"score": "like", "time_in_call_secs": 1},
                    "llm_override": "test-value",
                    "producing_llm": "test-value",
                    "time_in_call_secs": 1,
                    "conversation_turn_metrics": {
                        "convai_asr_provider": "test-value",
                        "convai_tts_model": "test-value",
                        "convai_tts_cascade": "test-value",
                        "voice_id": "test-value",
                        "language": "test-value",
                    },
                    "rag_retrieval_info": {
                        "chunks": [
                            {
                                "document_id": "test-value",
                                "chunk_id": "test-value",
                                "vector_distance": 1,
                            }
                        ],
                        "embedding_model": "e5_mistral_7b_instruct",
                        "retrieval_query": "test-value",
                        "rag_latency_secs": 1,
                        "used_chunk_ids": ["test-value"],
                    },
                    "llm_usage": {},
                    "interrupted": True,
                    "ignored_as_backchannel": True,
                    "platform_event": "user_turn_timeout",
                    "original_message": "test-value",
                    "reasoning": [{"summary": "test-value", "provider_redact": True}],
                    "source_medium": "audio",
                    "source_event_id": 1,
                    "used_static_kb_document_ids": ["test-value"],
                    "user_identifier": "test-value",
                    "id": "test-value",
                    "created_at_unix_ms": 1,
                    "triggered_guardrails": [
                        {"guardrail_type": "custom", "guardrail_name": "test-value"}
                    ],
                    "file_input": {
                        "file_id": "test-value",
                        "original_filename": "test-value",
                        "mime_type": "test-value",
                        "file_url": "test-value",
                    },
                    "file_inputs": [
                        {
                            "file_id": "test-value",
                            "original_filename": "test-value",
                            "mime_type": "test-value",
                            "file_url": "test-value",
                        }
                    ],
                    "contextual_update_info": {
                        "context_id": "test-value",
                        "is_superseded": True,
                    },
                    "reasoned": True,
                }
            ],
            "tag_ids": ["test-value"],
            "otlp_traces": {"key": {}},
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.conversations

    result = service.get(conversation_id="test-value", format="json")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/conversations/test-value"
    assert captured.query.get("format") == ["json"]
    assert result is not None


def test_delete_sends_real_wire_request(transport):
    stub = transport(200, {}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.conversations

    result = service.delete(conversation_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert captured.path == "/v1/convai/conversations/test-value"
    assert result is not None


def test_get_summary_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "conversation_id": "test-value",
            "agent_id": "test-value",
            "status": "initiated",
            "call_summary_title": "test-value",
            "transcript_summary": "test-value",
            "call_successful": "success",
            "message_count": 1,
            "messages": [{"role": "user", "message": "test-value"}],
            "messages_omitted": True,
            "note": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.conversations

    result = service.get_summary(conversation_id="test-value", max_messages=1)

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/conversations/test-value/summary"
    assert captured.query.get("max_messages") == ["1"]
    assert result is not None


def test_get_sip_messages_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "sip_messages": [
                {
                    "call_id": "test-value",
                    "phone_numbers": ["test-value"],
                    "local_address": "test-value",
                    "remote_address": "test-value",
                    "transport": "test-value",
                    "raw_message": "test-value",
                    "error_message": "test-value",
                    "direction": "in",
                    "created_at_unix_micro": 1,
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.conversations

    result = service.get_sip_messages(
        conversation_id="test-value", page_size=1, cursor="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/conversations/test-value/sip-messages"
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("cursor") == ["test-value"]
    assert result is not None


def test_send_message_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "turn_id": "test-value",
            "status": "in_progress",
            "output": [
                {
                    "type": "text",
                    "role": "agent",
                    "id": "test-value",
                    "text": "test-value",
                    "created_at_unix_ms": 1,
                }
            ],
            "error": {
                "type": "test-value",
                "code": "test-value",
                "message": "test-value",
            },
            "required_actions": [
                {
                    "type": "client_tool_call",
                    "tool_call_id": "test-value",
                    "tool_name": "test-value",
                    "parameters": {"key": {}},
                }
            ],
            "stream_cursor": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.conversations

    result = service.send_message(
        conversation_id="test-value",
        input=[
            {
                "type": "user_message",
                "content": [{"type": "text", "text": "test-value"}],
            }
        ],
        background=True,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/conversations/test-value/messages"
    assert captured.json_body == {
        "input": [
            {
                "type": "user_message",
                "content": [{"type": "text", "text": "test-value"}],
            }
        ],
        "background": True,
    }
    assert result is not None


def test_get_turn_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "turn_id": "test-value",
            "status": "in_progress",
            "output": [
                {
                    "type": "text",
                    "role": "agent",
                    "id": "test-value",
                    "text": "test-value",
                    "created_at_unix_ms": 1,
                }
            ],
            "error": {
                "type": "test-value",
                "code": "test-value",
                "message": "test-value",
            },
            "required_actions": [
                {
                    "type": "client_tool_call",
                    "tool_call_id": "test-value",
                    "tool_name": "test-value",
                    "parameters": {"key": {}},
                }
            ],
            "stream_cursor": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.conversations

    result = service.get_turn(conversation_id="test-value", turn_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/conversations/test-value/turns/test-value"
    assert result is not None


def test_stop_turn_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "turn_id": "test-value",
            "status": "in_progress",
            "output": [
                {
                    "type": "text",
                    "role": "agent",
                    "id": "test-value",
                    "text": "test-value",
                    "created_at_unix_ms": 1,
                }
            ],
            "error": {
                "type": "test-value",
                "code": "test-value",
                "message": "test-value",
            },
            "required_actions": [
                {
                    "type": "client_tool_call",
                    "tool_call_id": "test-value",
                    "tool_name": "test-value",
                    "parameters": {"key": {}},
                }
            ],
            "stream_cursor": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.conversations

    result = service.stop_turn(
        conversation_id="test-value", request={"turn_id": "test-value"}
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/conversations/test-value/stop"
    assert captured.json_body == {"turn_id": "test-value"}
    assert result is not None
