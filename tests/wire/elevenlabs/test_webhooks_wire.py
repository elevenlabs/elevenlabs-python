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


def test_list_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "webhooks": [
                {
                    "name": "test-value",
                    "webhook_id": "test-value",
                    "webhook_url": "test-value",
                    "is_disabled": True,
                    "is_auto_disabled": True,
                    "created_at_unix": 1,
                    "auth_type": "hmac",
                    "usage": [{"usage_type": "ConvAI Agent Settings"}],
                    "events": ["voice_library_removal_notice"],
                    "most_recent_failure_error_code": 1,
                    "most_recent_failure_timestamp": 1,
                }
            ]
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).webhooks

    result = service.list(include_usages=True)

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/workspace/webhooks"
    assert captured.query.get("include_usages") == ["true"]
    assert result is not None


def test_create_sends_real_wire_request(transport):
    stub = transport(
        200,
        {"webhook_id": "test-value", "webhook_secret": "test-value"},
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).webhooks

    result = service.create(
        settings={
            "auth_type": "hmac",
            "name": "test-value",
            "webhook_url": "test-value",
            "request_headers": {"key": "test-value"},
            "log_redacted_fields": ["test-value"],
        }
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/workspace/webhooks"
    assert captured.json_body == {
        "settings": {
            "auth_type": "hmac",
            "name": "test-value",
            "webhook_url": "test-value",
            "request_headers": {"key": "test-value"},
            "log_redacted_fields": ["test-value"],
        }
    }
    assert result is not None


def test_update_sends_real_wire_request(transport):
    stub = transport(200, {"status": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).webhooks

    result = service.update(
        webhook_id="test-value",
        is_disabled=True,
        name="test-value",
        retry_enabled=True,
        request_headers={"key": "test-value"},
        events=["voice_library_removal_notice"],
        log_redacted_fields=["test-value"],
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PATCH"
    assert captured.path == "/v1/workspace/webhooks/test-value"
    assert captured.json_body == {
        "is_disabled": True,
        "name": "test-value",
        "retry_enabled": True,
        "request_headers": {"key": "test-value"},
        "events": ["voice_library_removal_notice"],
        "log_redacted_fields": ["test-value"],
    }
    assert result is not None


def test_delete_sends_real_wire_request(transport):
    stub = transport(200, {"status": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).webhooks

    result = service.delete(webhook_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert captured.path == "/v1/workspace/webhooks/test-value"
    assert result is not None


def test_test_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "delivery_id": "test-value",
            "outcome": "delivered",
            "response_code": 1,
            "latency_ms": 1,
            "response_content_type": "test-value",
            "response_body_bytes": 1,
            "failure_origin": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).webhooks

    result = service.test(
        webhook_id="test-value", webhook_type="project_conversion_status"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/workspace/webhooks/test-value/test"
    assert captured.json_body == {"webhook_type": "project_conversion_status"}
    assert result is not None


def test_redeliver_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "delivery_id": "test-value",
            "outcome": "delivered",
            "response_code": 1,
            "latency_ms": 1,
            "response_content_type": "test-value",
            "response_body_bytes": 1,
            "failure_origin": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).webhooks

    result = service.redeliver(webhook_id="test-value", delivery_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert (
        captured.path
        == "/v1/workspace/webhooks/test-value/deliveries/test-value/redeliver"
    )
    assert result is not None
