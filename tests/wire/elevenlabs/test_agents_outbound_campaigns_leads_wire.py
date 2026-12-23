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
EXPECTED_REQUEST_TESTS = 4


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
            "leads": [
                {
                    "lead_id": "test-value",
                    "recipient_id": "test-value",
                    "phone_number": "test-value",
                    "phone_numbers": ["test-value"],
                    "phone_numbers_index": 1,
                    "timezone_override": "test-value",
                    "user_id": "test-value",
                    "attempt_count": 1,
                    "failure_count": 1,
                    "callback_count": 1,
                    "redirect_count": 1,
                    "do_not_call": True,
                    "terminal_disposition": "campaign_ended",
                    "created_at_unix": 1,
                    "updated_at_unix": 1,
                    "dynamic_variables": {"key": {}},
                    "overrides": {
                        "language": "test-value",
                        "first_message": "test-value",
                        "prompt": "test-value",
                        "voice_id": "test-value",
                    },
                    "delivery": {
                        "status": "pending",
                        "stage": "queued",
                        "sent_at_unix": 1,
                        "delivered_at_unix": 1,
                        "read_at_unix": 1,
                        "replied_at_unix": 1,
                        "failed_at_unix": 1,
                        "error_message": "test-value",
                    },
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.outbound_campaigns.leads

    result = service.list(
        campaign_id="test-value",
        page_size=1,
        search="test-value",
        status="in_progress",
        disposition=["campaign_ended"],
        cursor="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/outbound-campaigns/campaigns/test-value/leads"
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("search") == ["test-value"]
    assert captured.query.get("status") == ["in_progress"]
    assert captured.query.get("disposition") == ["campaign_ended"]
    assert captured.query.get("cursor") == ["test-value"]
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
            "added": 1,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.outbound_campaigns.leads

    result = service.create(
        campaign_id="test-value",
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
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/outbound-campaigns/campaigns/test-value/leads"
    assert captured.json_body == {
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
        ]
    }
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "lead_id": "test-value",
            "recipient_id": "test-value",
            "phone_number": "test-value",
            "phone_numbers": ["test-value"],
            "phone_numbers_index": 1,
            "timezone_override": "test-value",
            "user_id": "test-value",
            "attempt_count": 1,
            "failure_count": 1,
            "callback_count": 1,
            "redirect_count": 1,
            "do_not_call": True,
            "terminal_disposition": "campaign_ended",
            "created_at_unix": 1,
            "updated_at_unix": 1,
            "dynamic_variables": {"key": {}},
            "overrides": {
                "language": "test-value",
                "first_message": "test-value",
                "prompt": "test-value",
                "voice_id": "test-value",
            },
            "delivery": {
                "status": "pending",
                "stage": "queued",
                "sent_at_unix": 1,
                "delivered_at_unix": 1,
                "read_at_unix": 1,
                "replied_at_unix": 1,
                "failed_at_unix": 1,
                "error_message": "test-value",
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.outbound_campaigns.leads

    result = service.get(campaign_id="test-value", lead_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert (
        captured.path
        == "/v1/convai/outbound-campaigns/campaigns/test-value/leads/test-value"
    )
    assert result is not None


def test_delete_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "campaign_id": "test-value",
            "lead_id": "test-value",
            "has_calls_in_flight": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.outbound_campaigns.leads

    result = service.delete(campaign_id="test-value", lead_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert (
        captured.path
        == "/v1/convai/outbound-campaigns/campaigns/test-value/leads/test-value"
    )
    assert result is not None
