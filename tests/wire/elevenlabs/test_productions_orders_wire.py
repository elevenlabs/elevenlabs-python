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
EXPECTED_REQUEST_TESTS = 5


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
            "orders": [
                {
                    "order_id": "test-value",
                    "name": "test-value",
                    "state": "open",
                    "total_amount_usd": 1,
                    "sandbox": True,
                    "submitted_at": "test-value",
                    "updated_at": "test-value",
                    "cancel_reason": "test-value",
                }
            ]
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).productions.orders

    result = service.list(
        page_size=100,
        offset=0,
        status=["open"],
        start_date="test-value",
        end_date="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/productions/orders"
    assert captured.query.get("page_size") == ["100"]
    assert captured.query.get("offset") == ["0"]
    assert captured.query.get("status") == ["open"]
    assert captured.query.get("start_date") == ["test-value"]
    assert captured.query.get("end_date") == ["test-value"]
    assert result is not None


def test_create_sends_real_wire_request(transport):
    stub = transport(
        200, {"order_id": "test-value", "sandbox": True}, "application/json"
    )
    service = BaseElevenLabs(base_url=BASE_URL).productions.orders

    result = service.create(request={"sandbox": True})

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/productions/orders"
    assert captured.json_body == {"sandbox": True}
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "order_id": "test-value",
            "name": "test-value",
            "state": "open",
            "items": [
                {
                    "item_id": "test-value",
                    "item": {
                        "media_id": "test-value",
                        "source_language": "test-value",
                        "destination_languages": ["test-value"],
                        "include_captions": True,
                        "include_source_captions": True,
                        "instructions": "test-value",
                        "captions_sdh": True,
                        "kind": "dub",
                    },
                    "quote": {"amount_usd": 1},
                }
            ],
            "total_amount_usd": 1,
            "sandbox": True,
            "created_at": "test-value",
            "submitted_at": "test-value",
            "paid_at": "test-value",
            "accepted_at": "test-value",
            "completed_at": "test-value",
            "cancel_reason": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).productions.orders

    result = service.get(order_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/productions/orders/test-value"
    assert result is not None


def test_update_sends_real_wire_request(transport):
    stub = transport(200, {"name": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).productions.orders

    result = service.update(order_id="test-value", request={"name": "test-value"})

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PATCH"
    assert captured.path == "/v1/productions/orders/test-value"
    assert captured.json_body == {"request": {"name": "test-value"}}
    assert result is not None


def test_submit_sends_real_wire_request(transport):
    stub = transport(
        200,
        {"order_id": "test-value", "state": "open", "submitted_at": "test-value"},
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).productions.orders

    result = service.submit(order_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/productions/orders/test-value/submit"
    assert result is not None
