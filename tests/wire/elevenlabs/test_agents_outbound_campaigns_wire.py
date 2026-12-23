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


def test_list_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "campaigns": [
                {
                    "campaign_id": "test-value",
                    "call_name": "test-value",
                    "agent_id": "test-value",
                    "channel_config": {
                        "agent_phone_number_id": "test-value",
                        "channel": "phone",
                    },
                    "status": "draft",
                    "policy": {
                        "timezone": "test-value",
                        "retry": {
                            "retry_delay_seconds": 1,
                            "max_short_retries": 0,
                            "max_total_calls": 1,
                            "max_callbacks": 0,
                            "max_redirects": 0,
                            "rotate_step_seconds": 1,
                            "max_consecutive_failures_per_number": 1,
                        },
                        "calling_periods": [
                            {
                                "weekdays": [1],
                                "intervals": [
                                    {"start": "test-value", "end": "test-value"}
                                ],
                            }
                        ],
                        "data_collection": {
                            "callback_time": "test-value",
                            "redirect_phone_number": "test-value",
                            "stop": "test-value",
                            "mappings": {"key": "test-value"},
                        },
                        "followup_context": {
                            "call_type": True,
                            "previous_conversation_id": True,
                            "previous_summary": True,
                            "previous_transcript": True,
                        },
                    },
                    "variant": "simple",
                    "source": "ui",
                    "created_at_unix": 1,
                    "created_by_user_id": "test-value",
                    "scheduled_time_unix": 1,
                    "updated_at_unix": 1,
                    "branch_id": "test-value",
                    "environment": "test-value",
                    "target_concurrency_limit": 1,
                    "channel": "phone",
                    "mode": "voice",
                    "counts": {"leads": 1, "terminal_leads": 1, "open_attention": 1},
                    "agent_name": "test-value",
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.outbound_campaigns

    result = service.list(
        page_size=1,
        status=["draft"],
        agent_id="test-value",
        channel="phone",
        mode="voice",
        search="test-value",
        cursor="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/outbound-campaigns/campaigns"
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("status") == ["draft"]
    assert captured.query.get("agent_id") == ["test-value"]
    assert captured.query.get("channel") == ["phone"]
    assert captured.query.get("mode") == ["voice"]
    assert captured.query.get("search") == ["test-value"]
    assert captured.query.get("cursor") == ["test-value"]
    assert result is not None


def test_pause_all_sends_real_wire_request(transport):
    stub = transport(200, {"paused_campaign_ids": ["test-value"]}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.outbound_campaigns

    result = service.pause_all()

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/outbound-campaigns/campaigns/pause-all"
    assert result is not None


def test_stop_all_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "stopped_campaign_ids": ["test-value"],
            "stopping_campaign_ids": ["test-value"],
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.outbound_campaigns

    result = service.stop_all()

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/outbound-campaigns/campaigns/stop-all"
    assert result is not None


def test_create_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "campaign": {
                "campaign_id": "test-value",
                "call_name": "test-value",
                "agent_id": "test-value",
                "channel_config": {
                    "agent_phone_number_id": "test-value",
                    "channel": "phone",
                },
                "status": "draft",
                "policy": {
                    "timezone": "test-value",
                    "retry": {
                        "retry_delay_seconds": 1,
                        "max_short_retries": 0,
                        "max_total_calls": 1,
                        "max_callbacks": 0,
                        "max_redirects": 0,
                        "rotate_step_seconds": 1,
                        "max_consecutive_failures_per_number": 1,
                    },
                    "calling_periods": [
                        {
                            "weekdays": [1],
                            "intervals": [{"start": "test-value", "end": "test-value"}],
                        }
                    ],
                    "data_collection": {
                        "callback_time": "test-value",
                        "redirect_phone_number": "test-value",
                        "stop": "test-value",
                        "mappings": {"key": "test-value"},
                    },
                    "followup_context": {
                        "call_type": True,
                        "previous_conversation_id": True,
                        "previous_summary": True,
                        "previous_transcript": True,
                    },
                },
                "variant": "simple",
                "source": "ui",
                "created_at_unix": 1,
                "created_by_user_id": "test-value",
                "scheduled_time_unix": 1,
                "updated_at_unix": 1,
                "branch_id": "test-value",
                "environment": "test-value",
                "target_concurrency_limit": 1,
                "channel": "phone",
                "mode": "voice",
                "counts": {"leads": 1, "terminal_leads": 1, "open_attention": 1},
                "agent_name": "test-value",
            },
            "created": True,
            "within_calling_window": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.outbound_campaigns

    result = service.create(
        call_name="test-value",
        agent_id="test-value",
        recipients=[
            {
                "phone_number": "test-value",
                "phone_numbers": ["test-value"],
                "whatsapp_user_id": "test-value",
                "id": "test-value",
                "timezone_override": "test-value",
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
            }
        ],
        scheduled_time_unix=0,
        timezone="test-value",
        branch_id="test-value",
        environment="test-value",
        target_concurrency_limit=1,
        idempotency_key="test-value",
        policy={
            "timezone": "test-value",
            "retry": {
                "retry_delay_seconds": 1,
                "max_short_retries": 0,
                "max_total_calls": 1,
                "max_callbacks": 0,
                "max_redirects": 0,
                "interval_placement": "start",
                "rotate_step_seconds": 1,
                "max_consecutive_failures_per_number": 1,
            },
            "calling_periods": [
                {
                    "weekdays": [0],
                    "intervals": [{"start": "test-value", "end": "test-value"}],
                }
            ],
            "date_overrides": [
                {
                    "start_date": "test-value",
                    "end_date": "test-value",
                    "intervals": [{"start": "test-value", "end": "test-value"}],
                    "name": "test-value",
                }
            ],
            "data_collection": {
                "callback_time": "test-value",
                "redirect_phone_number": "test-value",
                "stop": "test-value",
                "mappings": {"key": "test-value"},
            },
            "followup_context": {
                "call_type": True,
                "previous_conversation_id": True,
                "previous_summary": True,
                "previous_transcript": True,
            },
        },
        variant="simple",
        channel_config={
            "channel": "phone",
            "agent_phone_number_id": "test-value",
            "mode_config": {
                "ringing_timeout_secs": 1,
                "twilio_call_recording_enabled": True,
            },
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/outbound-campaigns/campaigns/submit"
    assert captured.json_body == {
        "call_name": "test-value",
        "agent_id": "test-value",
        "recipients": [
            {
                "phone_number": "test-value",
                "phone_numbers": ["test-value"],
                "whatsapp_user_id": "test-value",
                "id": "test-value",
                "timezone_override": "test-value",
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
            }
        ],
        "scheduled_time_unix": 0,
        "timezone": "test-value",
        "branch_id": "test-value",
        "environment": "test-value",
        "target_concurrency_limit": 1,
        "idempotency_key": "test-value",
        "policy": {
            "timezone": "test-value",
            "retry": {
                "retry_delay_seconds": 1,
                "max_short_retries": 0,
                "max_total_calls": 1,
                "max_callbacks": 0,
                "max_redirects": 0,
                "interval_placement": "start",
                "rotate_step_seconds": 1,
                "max_consecutive_failures_per_number": 1,
            },
            "calling_periods": [
                {
                    "weekdays": [0],
                    "intervals": [{"start": "test-value", "end": "test-value"}],
                }
            ],
            "date_overrides": [
                {
                    "start_date": "test-value",
                    "end_date": "test-value",
                    "intervals": [{"start": "test-value", "end": "test-value"}],
                    "name": "test-value",
                }
            ],
            "data_collection": {
                "callback_time": "test-value",
                "redirect_phone_number": "test-value",
                "stop": "test-value",
                "mappings": {"key": "test-value"},
            },
            "followup_context": {
                "call_type": True,
                "previous_conversation_id": True,
                "previous_summary": True,
                "previous_transcript": True,
            },
        },
        "variant": "simple",
        "channel_config": {
            "channel": "phone",
            "agent_phone_number_id": "test-value",
            "mode_config": {
                "ringing_timeout_secs": 1,
                "twilio_call_recording_enabled": True,
            },
        },
    }
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "campaign_id": "test-value",
            "call_name": "test-value",
            "agent_id": "test-value",
            "channel_config": {
                "agent_phone_number_id": "test-value",
                "channel": "phone",
            },
            "status": "draft",
            "policy": {
                "timezone": "test-value",
                "retry": {
                    "retry_delay_seconds": 1,
                    "max_short_retries": 0,
                    "max_total_calls": 1,
                    "max_callbacks": 0,
                    "max_redirects": 0,
                    "rotate_step_seconds": 1,
                    "max_consecutive_failures_per_number": 1,
                },
                "calling_periods": [
                    {
                        "weekdays": [1],
                        "intervals": [{"start": "test-value", "end": "test-value"}],
                    }
                ],
                "date_overrides": [
                    {
                        "start_date": "test-value",
                        "end_date": "test-value",
                        "name": "test-value",
                    }
                ],
                "data_collection": {
                    "callback_time": "test-value",
                    "redirect_phone_number": "test-value",
                    "stop": "test-value",
                    "mappings": {"key": "test-value"},
                },
                "followup_context": {
                    "call_type": True,
                    "previous_conversation_id": True,
                    "previous_summary": True,
                    "previous_transcript": True,
                },
            },
            "variant": "simple",
            "source": "ui",
            "created_at_unix": 1,
            "created_by_user_id": "test-value",
            "scheduled_time_unix": 1,
            "updated_at_unix": 1,
            "branch_id": "test-value",
            "environment": "test-value",
            "target_concurrency_limit": 1,
            "channel": "phone",
            "mode": "voice",
            "counts": {
                "leads": 1,
                "terminal_leads": 1,
                "open_attention": 1,
                "delivery": {
                    "sent": 1,
                    "delivered": 1,
                    "read": 1,
                    "replied": 1,
                    "failed": 1,
                },
            },
            "agent_name": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.outbound_campaigns

    result = service.get(campaign_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/outbound-campaigns/campaigns/test-value"
    assert result is not None


def test_get_progress_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "leads": {
                "total": 1,
                "uncalled": 1,
                "leads_needing_attention": 1,
                "active": 1,
                "finished": 1,
                "finished_by_disposition": {"key": 1},
            },
            "conversations": {
                "scheduled": 1,
                "scheduled_by_type": {"key": 1},
                "awaiting_permission": 1,
                "in_progress": 1,
                "awaiting_analysis": 1,
            },
            "next_call_time_unix": 1,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.outbound_campaigns

    result = service.get_progress(campaign_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert (
        captured.path == "/v1/convai/outbound-campaigns/campaigns/test-value/progress"
    )
    assert result is not None


def test_get_follow_up_requests_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "callbacks": {
                "requested": 1,
                "requested_by_disposition": {"key": 1},
                "distinct_leads": 1,
            },
            "redirects": {
                "requested": 1,
                "requested_by_disposition": {"key": 1},
                "distinct_leads": 1,
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.outbound_campaigns

    result = service.get_follow_up_requests(campaign_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert (
        captured.path
        == "/v1/convai/outbound-campaigns/campaigns/test-value/follow-up-requests"
    )
    assert result is not None


def test_pause_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "campaign_id": "test-value",
            "call_name": "test-value",
            "agent_id": "test-value",
            "channel_config": {
                "agent_phone_number_id": "test-value",
                "channel": "phone",
            },
            "status": "draft",
            "policy": {
                "timezone": "test-value",
                "retry": {
                    "retry_delay_seconds": 1,
                    "max_short_retries": 0,
                    "max_total_calls": 1,
                    "max_callbacks": 0,
                    "max_redirects": 0,
                    "rotate_step_seconds": 1,
                    "max_consecutive_failures_per_number": 1,
                },
                "calling_periods": [
                    {
                        "weekdays": [1],
                        "intervals": [{"start": "test-value", "end": "test-value"}],
                    }
                ],
                "date_overrides": [
                    {
                        "start_date": "test-value",
                        "end_date": "test-value",
                        "name": "test-value",
                    }
                ],
                "data_collection": {
                    "callback_time": "test-value",
                    "redirect_phone_number": "test-value",
                    "stop": "test-value",
                    "mappings": {"key": "test-value"},
                },
                "followup_context": {
                    "call_type": True,
                    "previous_conversation_id": True,
                    "previous_summary": True,
                    "previous_transcript": True,
                },
            },
            "variant": "simple",
            "source": "ui",
            "created_at_unix": 1,
            "created_by_user_id": "test-value",
            "scheduled_time_unix": 1,
            "updated_at_unix": 1,
            "branch_id": "test-value",
            "environment": "test-value",
            "target_concurrency_limit": 1,
            "channel": "phone",
            "mode": "voice",
            "counts": {
                "leads": 1,
                "terminal_leads": 1,
                "open_attention": 1,
                "delivery": {
                    "sent": 1,
                    "delivered": 1,
                    "read": 1,
                    "replied": 1,
                    "failed": 1,
                },
            },
            "agent_name": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.outbound_campaigns

    result = service.pause(campaign_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/outbound-campaigns/campaigns/test-value/pause"
    assert result is not None


def test_resume_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "campaign_id": "test-value",
            "call_name": "test-value",
            "agent_id": "test-value",
            "channel_config": {
                "agent_phone_number_id": "test-value",
                "channel": "phone",
            },
            "status": "draft",
            "policy": {
                "timezone": "test-value",
                "retry": {
                    "retry_delay_seconds": 1,
                    "max_short_retries": 0,
                    "max_total_calls": 1,
                    "max_callbacks": 0,
                    "max_redirects": 0,
                    "rotate_step_seconds": 1,
                    "max_consecutive_failures_per_number": 1,
                },
                "calling_periods": [
                    {
                        "weekdays": [1],
                        "intervals": [{"start": "test-value", "end": "test-value"}],
                    }
                ],
                "date_overrides": [
                    {
                        "start_date": "test-value",
                        "end_date": "test-value",
                        "name": "test-value",
                    }
                ],
                "data_collection": {
                    "callback_time": "test-value",
                    "redirect_phone_number": "test-value",
                    "stop": "test-value",
                    "mappings": {"key": "test-value"},
                },
                "followup_context": {
                    "call_type": True,
                    "previous_conversation_id": True,
                    "previous_summary": True,
                    "previous_transcript": True,
                },
            },
            "variant": "simple",
            "source": "ui",
            "created_at_unix": 1,
            "created_by_user_id": "test-value",
            "scheduled_time_unix": 1,
            "updated_at_unix": 1,
            "branch_id": "test-value",
            "environment": "test-value",
            "target_concurrency_limit": 1,
            "channel": "phone",
            "mode": "voice",
            "counts": {
                "leads": 1,
                "terminal_leads": 1,
                "open_attention": 1,
                "delivery": {
                    "sent": 1,
                    "delivered": 1,
                    "read": 1,
                    "replied": 1,
                    "failed": 1,
                },
            },
            "agent_name": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.outbound_campaigns

    result = service.resume(campaign_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/outbound-campaigns/campaigns/test-value/resume"
    assert result is not None


def test_stop_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "campaign_id": "test-value",
            "call_name": "test-value",
            "agent_id": "test-value",
            "channel_config": {
                "agent_phone_number_id": "test-value",
                "channel": "phone",
            },
            "status": "draft",
            "policy": {
                "timezone": "test-value",
                "retry": {
                    "retry_delay_seconds": 1,
                    "max_short_retries": 0,
                    "max_total_calls": 1,
                    "max_callbacks": 0,
                    "max_redirects": 0,
                    "rotate_step_seconds": 1,
                    "max_consecutive_failures_per_number": 1,
                },
                "calling_periods": [
                    {
                        "weekdays": [1],
                        "intervals": [{"start": "test-value", "end": "test-value"}],
                    }
                ],
                "date_overrides": [
                    {
                        "start_date": "test-value",
                        "end_date": "test-value",
                        "name": "test-value",
                    }
                ],
                "data_collection": {
                    "callback_time": "test-value",
                    "redirect_phone_number": "test-value",
                    "stop": "test-value",
                    "mappings": {"key": "test-value"},
                },
                "followup_context": {
                    "call_type": True,
                    "previous_conversation_id": True,
                    "previous_summary": True,
                    "previous_transcript": True,
                },
            },
            "variant": "simple",
            "source": "ui",
            "created_at_unix": 1,
            "created_by_user_id": "test-value",
            "scheduled_time_unix": 1,
            "updated_at_unix": 1,
            "branch_id": "test-value",
            "environment": "test-value",
            "target_concurrency_limit": 1,
            "channel": "phone",
            "mode": "voice",
            "counts": {
                "leads": 1,
                "terminal_leads": 1,
                "open_attention": 1,
                "delivery": {
                    "sent": 1,
                    "delivered": 1,
                    "read": 1,
                    "replied": 1,
                    "failed": 1,
                },
            },
            "agent_name": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.outbound_campaigns

    result = service.stop(campaign_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/outbound-campaigns/campaigns/test-value/stop"
    assert result is not None
