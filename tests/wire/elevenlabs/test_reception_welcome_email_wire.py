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
EXPECTED_REQUEST_TESTS = 3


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


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "copy": {
                "details_table": [{}],
                "subject": [{"value": "test-value", "type": "text"}],
                "heading": [{"value": "test-value", "type": "text"}],
                "greeting": [{"value": "test-value", "type": "text"}],
                "intro": [{"value": "test-value", "type": "text"}],
                "body": [{"value": "test-value", "type": "text"}],
                "cta_label": [{"value": "test-value", "type": "text"}],
                "closing": [{"value": "test-value", "type": "text"}],
            },
            "is_default": True,
            "language": "en",
            "allowed_placeholders": ["test-value"],
            "preview": {
                "brand_values": {"key": "test-value"},
                "from_line": "test-value",
                "product_name": "test-value",
                "logo_url": "test-value",
                "brand_color": "test-value",
                "button_text_color": "test-value",
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).reception.welcome_email

    result = service.get(language="en")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/reception/reseller/welcome-email"
    assert captured.query.get("language") == ["en"]
    assert result is not None


def test_update_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "copy": {
                "details_table": [{}],
                "subject": [{"value": "test-value", "type": "text"}],
                "heading": [{"value": "test-value", "type": "text"}],
                "greeting": [{"value": "test-value", "type": "text"}],
                "intro": [{"value": "test-value", "type": "text"}],
                "body": [{"value": "test-value", "type": "text"}],
                "cta_label": [{"value": "test-value", "type": "text"}],
                "closing": [{"value": "test-value", "type": "text"}],
            },
            "is_default": True,
            "language": "en",
            "allowed_placeholders": ["test-value"],
            "preview": {
                "brand_values": {"key": "test-value"},
                "from_line": "test-value",
                "product_name": "test-value",
                "logo_url": "test-value",
                "brand_color": "test-value",
                "button_text_color": "test-value",
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).reception.welcome_email

    result = service.update(
        language="en",
        details_table=[
            {
                "label": [{"value": "test-value", "type": "text"}],
                "value": [{"value": "test-value", "type": "text"}],
            }
        ],
        subject=[{"type": "text", "value": "test-value"}],
        heading=[{"type": "text", "value": "test-value"}],
        greeting=[{"type": "text", "value": "test-value"}],
        intro=[{"type": "text", "value": "test-value"}],
        body=[{"type": "text", "value": "test-value"}],
        cta_label=[{"type": "text", "value": "test-value"}],
        closing=[{"type": "text", "value": "test-value"}],
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PUT"
    assert captured.path == "/v1/reception/reseller/welcome-email"
    assert captured.query.get("language") == ["en"]
    assert captured.json_body == {
        "details_table": [
            {
                "label": [{"value": "test-value", "type": "text"}],
                "value": [{"value": "test-value", "type": "text"}],
            }
        ],
        "subject": [{"type": "text", "value": "test-value"}],
        "heading": [{"type": "text", "value": "test-value"}],
        "greeting": [{"type": "text", "value": "test-value"}],
        "intro": [{"type": "text", "value": "test-value"}],
        "body": [{"type": "text", "value": "test-value"}],
        "cta_label": [{"type": "text", "value": "test-value"}],
        "closing": [{"type": "text", "value": "test-value"}],
    }
    assert result is not None


def test_reset_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "copy": {
                "details_table": [{}],
                "subject": [{"value": "test-value", "type": "text"}],
                "heading": [{"value": "test-value", "type": "text"}],
                "greeting": [{"value": "test-value", "type": "text"}],
                "intro": [{"value": "test-value", "type": "text"}],
                "body": [{"value": "test-value", "type": "text"}],
                "cta_label": [{"value": "test-value", "type": "text"}],
                "closing": [{"value": "test-value", "type": "text"}],
            },
            "is_default": True,
            "language": "en",
            "allowed_placeholders": ["test-value"],
            "preview": {
                "brand_values": {"key": "test-value"},
                "from_line": "test-value",
                "product_name": "test-value",
                "logo_url": "test-value",
                "brand_color": "test-value",
                "button_text_color": "test-value",
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).reception.welcome_email

    result = service.reset(language="en")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/reception/reseller/welcome-email/reset"
    assert captured.query.get("language") == ["en"]
    assert result is not None
