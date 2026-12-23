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


def test_list_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "conversations": [
                {
                    "conversation_id": "test-value",
                    "workspace_id": "test-value",
                    "agent_id": "test-value",
                    "channel": "phone",
                    "direction": "inbound",
                    "call_sid": "test-value",
                    "status": "initiated",
                    "start_time_unix_secs": 1,
                    "call_duration_secs": 1,
                    "usage": {
                        "channels": [{"channel": "phone", "quantity": 1}],
                        "llm_tokens": [
                            {
                                "charge_type": "llm_input_tokens",
                                "model": "gpt-4o-mini",
                                "quantity": 1,
                            }
                        ],
                        "state": "within_allowance",
                    },
                    "analysis": {
                        "title": "test-value",
                        "summary": "test-value",
                        "intent": "test-value",
                        "priority": "emergency",
                        "is_spam": True,
                    },
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).reception.conversations

    result = service.list(
        agent_id="test-value",
        cursor="test-value",
        page_size=1,
        call_start_after_unix=1,
        call_start_before_unix=1,
        xi_workspace_id="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/reception/conversations"
    assert captured.query.get("agent_id") == ["test-value"]
    assert captured.query.get("cursor") == ["test-value"]
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("call_start_after_unix") == ["1"]
    assert captured.query.get("call_start_before_unix") == ["1"]
    assert captured.headers.get("xi-workspace-id") == "test-value"
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "conversation_id": "test-value",
            "workspace_id": "test-value",
            "agent_id": "test-value",
            "channel": "phone",
            "direction": "inbound",
            "call_sid": "test-value",
            "status": "initiated",
            "start_time_unix_secs": 1,
            "call_duration_secs": 1,
            "usage": {
                "channels": [{"channel": "phone", "quantity": 1}],
                "llm_tokens": [
                    {
                        "charge_type": "llm_input_tokens",
                        "model": "gpt-4o-mini",
                        "quantity": 1,
                    }
                ],
                "state": "within_allowance",
            },
            "analysis": {
                "title": "test-value",
                "summary": "test-value",
                "intent": "test-value",
                "priority": "emergency",
                "is_spam": True,
            },
            "recording_available": True,
            "transcript": [
                {
                    "role": "receptionist",
                    "message": "test-value",
                    "time_in_call_secs": 1,
                }
            ],
            "messages": [
                {
                    "message_id": "test-value",
                    "body": "test-value",
                    "from_name": "test-value",
                    "from_phone": "test-value",
                    "phone_verified": True,
                    "label": "test-value",
                    "priority": "emergency",
                    "created_at_unix": 1,
                }
            ],
            "knowledge_gaps": [
                {
                    "knowledge_gap_id": "test-value",
                    "question": "test-value",
                    "answer": "test-value",
                    "status": "open",
                    "created_at_unix": 1,
                }
            ],
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).reception.conversations

    result = service.get(conversation_id="test-value", xi_workspace_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/reception/conversations/test-value"
    assert captured.headers.get("xi-workspace-id") == "test-value"
    assert result is not None
