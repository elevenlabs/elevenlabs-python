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
EXPECTED_REQUEST_TESTS = 2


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


def test_run_sends_real_wire_request(transport):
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
    service = BaseElevenLabs(base_url=BASE_URL).agents.conversations.analysis

    result = service.run(conversation_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/conversations/test-value/analysis/run"
    assert result is not None


def test_run_evaluation_sends_real_wire_request(transport):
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
    service = BaseElevenLabs(base_url=BASE_URL).agents.conversations.analysis

    result = service.run_evaluation(
        conversation_id="test-value",
        evaluation_id="test-value",
        scope="conversation",
        evaluated_agent_id="test-value",
        evaluated_branch_id="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert (
        captured.path == "/v1/convai/conversations/test-value/analysis/evaluations/run"
    )
    assert captured.json_body == {
        "evaluation_id": "test-value",
        "scope": "conversation",
        "evaluated_agent_id": "test-value",
        "evaluated_branch_id": "test-value",
    }
    assert result is not None
