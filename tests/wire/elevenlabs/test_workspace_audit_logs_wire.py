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
EXPECTED_REQUEST_TESTS = 1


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
            "entries": [
                {
                    "metadata": {"key": {}},
                    "time": 1,
                    "activity_id": 0,
                    "activity_name": "test-value",
                    "category_name": "test-value",
                    "category_uid": 1,
                    "class_name": "test-value",
                    "class_uid": 1,
                    "severity_id": 0,
                    "status_id": 0,
                    "actor": {
                        "user": {
                            "name": "test-value",
                            "uid": "test-value",
                            "type": "test-value",
                            "email_addr": "test-value",
                            "full_name": "test-value",
                            "domain": "test-value",
                        },
                        "app_name": "test-value",
                        "app_uid": "test-value",
                        "session": {"key": {}},
                    },
                    "device": {
                        "ip": "test-value",
                        "hostname": "test-value",
                        "type_id": 1,
                    },
                    "http_request": {
                        "http_method": "test-value",
                        "url": {
                            "url_string": "test-value",
                            "scheme": "test-value",
                            "hostname": "test-value",
                            "port": 1,
                            "path": "test-value",
                            "query_string": "test-value",
                        },
                        "user_agent": "test-value",
                        "x_forwarded_for": ["test-value"],
                    },
                    "message": "test-value",
                    "unmapped": {"key": {}},
                    "id": "test-value",
                    "time_dt": "test-value",
                    "type_uid": 1,
                    "type_name": "test-value",
                }
            ],
            "has_more": True,
            "next_cursor": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).workspace.audit_logs

    result = service.list(
        limit=1,
        cursor="test-value",
        time_from_unix_ms=1,
        time_to_unix_ms=1,
        actor_uid="test-value",
        class_name="Account Change",
        activity_name="Account Security Change",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/workspace/audit-logs"
    assert captured.query.get("limit") == ["1"]
    assert captured.query.get("cursor") == ["test-value"]
    assert captured.query.get("time_from_unix_ms") == ["1"]
    assert captured.query.get("time_to_unix_ms") == ["1"]
    assert captured.query.get("actor_uid") == ["test-value"]
    assert captured.query.get("class_name") == ["Account Change"]
    assert captured.query.get("activity_name") == ["Account Security Change"]
    assert result is not None
