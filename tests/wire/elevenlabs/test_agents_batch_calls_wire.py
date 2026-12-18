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
EXPECTED_REQUEST_TESTS = 6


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
    stub = transport(
        200,
        {
            "id": "test-value",
            "phone_number_id": "test-value",
            "phone_provider": "twilio",
            "whatsapp_params": {
                "whatsapp_phone_number_id": "test-value",
                "whatsapp_call_permission_request_template_name": "test-value",
                "whatsapp_call_permission_request_template_language_code": "test-value",
            },
            "name": "test-value",
            "agent_id": "test-value",
            "branch_id": "test-value",
            "environment": "test-value",
            "created_at_unix": 1,
            "scheduled_time_unix": 1,
            "timezone": "test-value",
            "total_calls_dispatched": 1,
            "total_calls_scheduled": 1,
            "total_calls_finished": 1,
            "last_updated_at_unix": 1,
            "status": "pending",
            "retry_count": 1,
            "telephony_call_config": {
                "ringing_timeout_secs": 1,
                "twilio_call_recording_enabled": True,
                "twilio_machine_detection": {},
            },
            "target_concurrency_limit": 1,
            "agent_name": "test-value",
            "branch_name": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.batch_calls

    result = service.create(
        call_name="test-value",
        agent_id="test-value",
        recipients=[
            {
                "id": "test-value",
                "phone_number": "test-value",
                "whatsapp_user_id": "test-value",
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
        scheduled_time_unix=1,
        agent_phone_number_id="test-value",
        whatsapp_params={
            "whatsapp_phone_number_id": "test-value",
            "whatsapp_call_permission_request_template_name": "test-value",
            "whatsapp_call_permission_request_template_language_code": "test-value",
        },
        timezone="test-value",
        branch_id="test-value",
        environment="test-value",
        telephony_call_config={
            "ringing_timeout_secs": 1,
            "twilio_call_recording_enabled": True,
            "twilio_machine_detection": {
                "mode": "enable",
                "actions": [{"action": "hang_up", "answered_by": ["human"]}],
            },
        },
        target_concurrency_limit=1,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/batch-calling/submit"
    assert captured.json_body == {
        "call_name": "test-value",
        "agent_id": "test-value",
        "recipients": [
            {
                "id": "test-value",
                "phone_number": "test-value",
                "whatsapp_user_id": "test-value",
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
        "scheduled_time_unix": 1,
        "agent_phone_number_id": "test-value",
        "whatsapp_params": {
            "whatsapp_phone_number_id": "test-value",
            "whatsapp_call_permission_request_template_name": "test-value",
            "whatsapp_call_permission_request_template_language_code": "test-value",
        },
        "timezone": "test-value",
        "branch_id": "test-value",
        "environment": "test-value",
        "telephony_call_config": {
            "ringing_timeout_secs": 1,
            "twilio_call_recording_enabled": True,
            "twilio_machine_detection": {
                "mode": "enable",
                "actions": [{"action": "hang_up", "answered_by": ["human"]}],
            },
        },
        "target_concurrency_limit": 1,
    }
    assert result is not None


def test_list_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "batch_calls": [
                {
                    "id": "test-value",
                    "phone_number_id": "test-value",
                    "phone_provider": "twilio",
                    "whatsapp_params": {
                        "whatsapp_phone_number_id": "test-value",
                        "whatsapp_call_permission_request_template_name": "test-value",
                        "whatsapp_call_permission_request_template_language_code": "test-value",
                    },
                    "name": "test-value",
                    "agent_id": "test-value",
                    "branch_id": "test-value",
                    "environment": "test-value",
                    "created_at_unix": 1,
                    "scheduled_time_unix": 1,
                    "timezone": "test-value",
                    "total_calls_dispatched": 1,
                    "total_calls_scheduled": 1,
                    "total_calls_finished": 1,
                    "last_updated_at_unix": 1,
                    "status": "pending",
                    "retry_count": 1,
                    "telephony_call_config": {
                        "ringing_timeout_secs": 1,
                        "twilio_call_recording_enabled": True,
                    },
                    "target_concurrency_limit": 1,
                    "agent_name": "test-value",
                    "branch_name": "test-value",
                }
            ],
            "next_doc": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.batch_calls

    result = service.list(limit=1, last_doc="test-value", agent_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/batch-calling/workspace"
    assert captured.query.get("limit") == ["1"]
    assert captured.query.get("last_doc") == ["test-value"]
    assert captured.query.get("agent_id") == ["test-value"]
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "phone_number_id": "test-value",
            "phone_provider": "twilio",
            "whatsapp_params": {
                "whatsapp_phone_number_id": "test-value",
                "whatsapp_call_permission_request_template_name": "test-value",
                "whatsapp_call_permission_request_template_language_code": "test-value",
            },
            "name": "test-value",
            "agent_id": "test-value",
            "branch_id": "test-value",
            "environment": "test-value",
            "created_at_unix": 1,
            "scheduled_time_unix": 1,
            "timezone": "test-value",
            "total_calls_dispatched": 1,
            "total_calls_scheduled": 1,
            "total_calls_finished": 1,
            "last_updated_at_unix": 1,
            "status": "pending",
            "retry_count": 1,
            "telephony_call_config": {
                "ringing_timeout_secs": 1,
                "twilio_call_recording_enabled": True,
                "twilio_machine_detection": {},
            },
            "target_concurrency_limit": 1,
            "agent_name": "test-value",
            "branch_name": "test-value",
            "recipients": [
                {
                    "id": "test-value",
                    "phone_number": "test-value",
                    "whatsapp_user_id": "test-value",
                    "status": "pending",
                    "created_at_unix": 1,
                    "updated_at_unix": 1,
                    "conversation_id": "test-value",
                    "conversation_initiation_client_data": {
                        "custom_llm_extra_body": {"key": {}},
                        "user_id": "test-value",
                        "branch_id": "test-value",
                        "environment": "test-value",
                        "starting_workflow_node_id": "test-value",
                        "procedure_ids": ["test-value"],
                        "start_procedure_ids": ["test-value"],
                        "dynamic_variables": {"key": {}},
                    },
                }
            ],
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.batch_calls

    result = service.get(batch_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/batch-calling/test-value"
    assert result is not None


def test_delete_sends_real_wire_request(transport):
    stub = transport(204, None, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.batch_calls

    service.delete(batch_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert captured.path == "/v1/convai/batch-calling/test-value"


def test_cancel_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "phone_number_id": "test-value",
            "phone_provider": "twilio",
            "whatsapp_params": {
                "whatsapp_phone_number_id": "test-value",
                "whatsapp_call_permission_request_template_name": "test-value",
                "whatsapp_call_permission_request_template_language_code": "test-value",
            },
            "name": "test-value",
            "agent_id": "test-value",
            "branch_id": "test-value",
            "environment": "test-value",
            "created_at_unix": 1,
            "scheduled_time_unix": 1,
            "timezone": "test-value",
            "total_calls_dispatched": 1,
            "total_calls_scheduled": 1,
            "total_calls_finished": 1,
            "last_updated_at_unix": 1,
            "status": "pending",
            "retry_count": 1,
            "telephony_call_config": {
                "ringing_timeout_secs": 1,
                "twilio_call_recording_enabled": True,
                "twilio_machine_detection": {},
            },
            "target_concurrency_limit": 1,
            "agent_name": "test-value",
            "branch_name": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.batch_calls

    result = service.cancel(batch_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/batch-calling/test-value/cancel"
    assert result is not None


def test_retry_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "phone_number_id": "test-value",
            "phone_provider": "twilio",
            "whatsapp_params": {
                "whatsapp_phone_number_id": "test-value",
                "whatsapp_call_permission_request_template_name": "test-value",
                "whatsapp_call_permission_request_template_language_code": "test-value",
            },
            "name": "test-value",
            "agent_id": "test-value",
            "branch_id": "test-value",
            "environment": "test-value",
            "created_at_unix": 1,
            "scheduled_time_unix": 1,
            "timezone": "test-value",
            "total_calls_dispatched": 1,
            "total_calls_scheduled": 1,
            "total_calls_finished": 1,
            "last_updated_at_unix": 1,
            "status": "pending",
            "retry_count": 1,
            "telephony_call_config": {
                "ringing_timeout_secs": 1,
                "twilio_call_recording_enabled": True,
                "twilio_machine_detection": {},
            },
            "target_concurrency_limit": 1,
            "agent_name": "test-value",
            "branch_name": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.batch_calls

    result = service.retry(batch_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/batch-calling/test-value/retry"
    assert result is not None
