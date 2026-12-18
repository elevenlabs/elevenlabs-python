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


def test_outbound_call_sends_real_wire_request(transport):
    stub = transport(
        200,
        {"success": True, "message": "test-value", "conversation_id": "test-value"},
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.whatsapp

    result = service.outbound_call(
        whatsapp_phone_number_id="test-value",
        whatsapp_user_id="test-value",
        whatsapp_call_permission_request_template_name="test-value",
        whatsapp_call_permission_request_template_language_code="test-value",
        agent_id="test-value",
        conversation_initiation_client_data={
            "conversation_config_override": {
                "asr": {"keywords": ["test-value"]},
                "turn": {"noisy_environment_message": "test-value"},
                "tts": {
                    "voice_id": "test-value",
                    "stability": 1,
                    "speed": 1,
                    "similarity_boost": 1,
                    "clone_strength": 1,
                    "gain_db": 1,
                },
                "conversation": {"text_only": True, "max_duration_seconds": 1},
                "agent": {
                    "first_message": "test-value",
                    "language": "test-value",
                    "max_conversation_duration_message": "test-value",
                },
            },
            "custom_llm_extra_body": {"key": {}},
            "user_id": "test-value",
            "source_info": {"source": "unknown", "version": "test-value"},
            "branch_id": "test-value",
            "environment": "test-value",
            "starting_workflow_node_id": "test-value",
            "procedure_ids": ["test-value"],
            "start_procedure_ids": ["test-value"],
            "dynamic_variables": {"key": {}},
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/whatsapp/outbound-call"
    assert captured.json_body == {
        "whatsapp_phone_number_id": "test-value",
        "whatsapp_user_id": "test-value",
        "whatsapp_call_permission_request_template_name": "test-value",
        "whatsapp_call_permission_request_template_language_code": "test-value",
        "agent_id": "test-value",
        "conversation_initiation_client_data": {
            "conversation_config_override": {
                "asr": {"keywords": ["test-value"]},
                "turn": {"noisy_environment_message": "test-value"},
                "tts": {
                    "voice_id": "test-value",
                    "stability": 1,
                    "speed": 1,
                    "similarity_boost": 1,
                    "clone_strength": 1,
                    "gain_db": 1,
                },
                "conversation": {"text_only": True, "max_duration_seconds": 1},
                "agent": {
                    "first_message": "test-value",
                    "language": "test-value",
                    "max_conversation_duration_message": "test-value",
                },
            },
            "custom_llm_extra_body": {"key": {}},
            "user_id": "test-value",
            "source_info": {"source": "unknown", "version": "test-value"},
            "branch_id": "test-value",
            "environment": "test-value",
            "starting_workflow_node_id": "test-value",
            "procedure_ids": ["test-value"],
            "start_procedure_ids": ["test-value"],
            "dynamic_variables": {"key": {}},
        },
    }
    assert result is not None


def test_outbound_message_sends_real_wire_request(transport):
    stub = transport(200, {"conversation_id": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.whatsapp

    result = service.outbound_message(
        whatsapp_phone_number_id="test-value",
        whatsapp_user_id="test-value",
        template_name="test-value",
        template_language_code="test-value",
        template_params=[
            {
                "type": "header",
                "parameters": [
                    {
                        "parameter_name": "test-value",
                        "text": "test-value",
                        "type": "text",
                    }
                ],
            }
        ],
        agent_id="test-value",
        conversation_initiation_client_data={
            "conversation_config_override": {
                "asr": {"keywords": ["test-value"]},
                "turn": {"noisy_environment_message": "test-value"},
                "tts": {
                    "voice_id": "test-value",
                    "stability": 1,
                    "speed": 1,
                    "similarity_boost": 1,
                    "clone_strength": 1,
                    "gain_db": 1,
                },
                "conversation": {"text_only": True, "max_duration_seconds": 1},
                "agent": {
                    "first_message": "test-value",
                    "language": "test-value",
                    "max_conversation_duration_message": "test-value",
                },
            },
            "custom_llm_extra_body": {"key": {}},
            "user_id": "test-value",
            "source_info": {"source": "unknown", "version": "test-value"},
            "branch_id": "test-value",
            "environment": "test-value",
            "starting_workflow_node_id": "test-value",
            "procedure_ids": ["test-value"],
            "start_procedure_ids": ["test-value"],
            "dynamic_variables": {"key": {}},
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/whatsapp/outbound-message"
    assert captured.json_body == {
        "whatsapp_phone_number_id": "test-value",
        "whatsapp_user_id": "test-value",
        "template_name": "test-value",
        "template_language_code": "test-value",
        "template_params": [
            {
                "type": "header",
                "parameters": [
                    {
                        "parameter_name": "test-value",
                        "text": "test-value",
                        "type": "text",
                    }
                ],
            }
        ],
        "agent_id": "test-value",
        "conversation_initiation_client_data": {
            "conversation_config_override": {
                "asr": {"keywords": ["test-value"]},
                "turn": {"noisy_environment_message": "test-value"},
                "tts": {
                    "voice_id": "test-value",
                    "stability": 1,
                    "speed": 1,
                    "similarity_boost": 1,
                    "clone_strength": 1,
                    "gain_db": 1,
                },
                "conversation": {"text_only": True, "max_duration_seconds": 1},
                "agent": {
                    "first_message": "test-value",
                    "language": "test-value",
                    "max_conversation_duration_message": "test-value",
                },
            },
            "custom_llm_extra_body": {"key": {}},
            "user_id": "test-value",
            "source_info": {"source": "unknown", "version": "test-value"},
            "branch_id": "test-value",
            "environment": "test-value",
            "starting_workflow_node_id": "test-value",
            "procedure_ids": ["test-value"],
            "start_procedure_ids": ["test-value"],
            "dynamic_variables": {"key": {}},
        },
    }
    assert result is not None
