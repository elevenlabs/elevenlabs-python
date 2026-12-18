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
EXPECTED_REQUEST_TESTS = 8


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


def test_list_conversation_groups_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "conversation_groups": [
                {
                    "id": "test-value",
                    "title": "test-value",
                    "description": "test-value",
                    "access_info": {
                        "is_creator": True,
                        "creator_name": "test-value",
                        "creator_email": "test-value",
                        "role": "admin",
                    },
                    "sharing": {"people_count": 1, "shared_with_everyone": True},
                    "created_at_unix_secs": 1,
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.realtime

    result = service.list_conversation_groups(
        page_size=1, search="test-value", cursor="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/realtime/conversation-groups"
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("search") == ["test-value"]
    assert captured.query.get("cursor") == ["test-value"]
    assert result is not None


def test_create_conversation_group_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "title": "test-value",
            "description": "test-value",
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
            "sharing": {
                "people_count": 1,
                "shared_with_everyone": True,
                "everyone_role": "admin",
            },
            "created_at_unix_secs": 1,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.realtime

    result = service.create_conversation_group(
        title="test-value", description="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/realtime/conversation-groups"
    assert captured.json_body == {"title": "test-value", "description": "test-value"}
    assert result is not None


def test_get_conversation_group_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "title": "test-value",
            "description": "test-value",
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
            "sharing": {
                "people_count": 1,
                "shared_with_everyone": True,
                "everyone_role": "admin",
            },
            "created_at_unix_secs": 1,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.realtime

    result = service.get_conversation_group(conversation_group_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/realtime/conversation-groups/test-value"
    assert result is not None


def test_update_conversation_group_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "title": "test-value",
            "description": "test-value",
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
            "sharing": {
                "people_count": 1,
                "shared_with_everyone": True,
                "everyone_role": "admin",
            },
            "created_at_unix_secs": 1,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.realtime

    result = service.update_conversation_group(
        conversation_group_id="test-value", title="test-value", description="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PATCH"
    assert captured.path == "/v1/convai/realtime/conversation-groups/test-value"
    assert captured.json_body == {"title": "test-value", "description": "test-value"}
    assert result is not None


def test_delete_conversation_group_sends_real_wire_request(transport):
    stub = transport(200, {}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.realtime

    result = service.delete_conversation_group(conversation_group_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert captured.path == "/v1/convai/realtime/conversation-groups/test-value"
    assert result is not None


def test_set_conversation_group_sends_real_wire_request(transport):
    stub = transport(200, {}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.realtime

    result = service.set_conversation_group(
        conversation_id="test-value", conversation_group_id="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PUT"
    assert (
        captured.path
        == "/v1/convai/realtime/conversations/test-value/conversation-group"
    )
    assert captured.json_body == {"conversation_group_id": "test-value"}
    assert result is not None


def test_clear_conversation_group_sends_real_wire_request(transport):
    stub = transport(200, {}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.realtime

    result = service.clear_conversation_group(conversation_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert (
        captured.path
        == "/v1/convai/realtime/conversations/test-value/conversation-group"
    )
    assert result is not None


def test_create_client_secret_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "value": "test-value",
            "expires_at": 1,
            "session": {
                "type": "realtime",
                "model": "eleven_realtime_v1_mini",
                "instructions": "test-value",
                "output_modalities": ["test-value"],
                "audio": {},
                "tools": [
                    {
                        "name": "test-value",
                        "description": "test-value",
                        "parameters": {"key": {}},
                        "response_timeout_secs": 1,
                        "type": "function",
                    }
                ],
                "tool_choice": "test-value",
                "temperature": 1,
                "max_response_output_tokens": 1,
                "max_duration_seconds": 60,
                "tracing": "auto",
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.realtime

    result = service.create_client_secret(
        request={
            "session": {
                "type": "realtime",
                "model": "eleven_realtime_v1_mini",
                "instructions": "test-value",
                "output_modalities": ["test-value"],
                "audio": {},
                "tools": [
                    {
                        "name": "test-value",
                        "description": "test-value",
                        "parameters": {"key": {}},
                        "response_timeout_secs": 1,
                        "type": "function",
                    }
                ],
                "tool_choice": "test-value",
                "temperature": 1,
                "max_response_output_tokens": 1,
                "max_duration_seconds": 60,
                "turn_detection": {
                    "create_response": True,
                    "interrupt_response": True,
                    "threshold": 1,
                    "prefix_padding_ms": 1,
                    "silence_duration_ms": 1,
                    "turn_timeout": 1,
                },
                "tracing": "auto",
                "include": ["test-value"],
                "parallel_tool_calls": True,
                "reasoning": {"key": {}},
                "truncation": "test-value",
                "prompt": {"key": {}},
            },
            "expires_after": {"anchor": "created_at", "seconds": 1},
        }
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/realtime/client_secrets"
    assert captured.json_body == {
        "session": {
            "type": "realtime",
            "model": "eleven_realtime_v1_mini",
            "instructions": "test-value",
            "output_modalities": ["test-value"],
            "audio": {},
            "tools": [
                {
                    "name": "test-value",
                    "description": "test-value",
                    "parameters": {"key": {}},
                    "response_timeout_secs": 1,
                    "type": "function",
                }
            ],
            "tool_choice": "test-value",
            "temperature": 1,
            "max_response_output_tokens": 1,
            "max_duration_seconds": 60,
            "turn_detection": {
                "create_response": True,
                "interrupt_response": True,
                "threshold": 1,
                "prefix_padding_ms": 1,
                "silence_duration_ms": 1,
                "turn_timeout": 1,
            },
            "tracing": "auto",
            "include": ["test-value"],
            "parallel_tool_calls": True,
            "reasoning": {"key": {}},
            "truncation": "test-value",
            "prompt": {"key": {}},
        },
        "expires_after": {"anchor": "created_at", "seconds": 1},
    }
    assert result is not None
