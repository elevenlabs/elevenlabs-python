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
            "success": True,
            "tools": [
                {
                    "name": "test-value",
                    "title": "test-value",
                    "description": "test-value",
                    "inputSchema": {"key": {}},
                    "execution": {},
                    "outputSchema": {"key": {}},
                    "icons": [
                        {
                            "src": "test-value",
                            "mimeType": "test-value",
                            "sizes": ["test-value"],
                        }
                    ],
                    "annotations": {
                        "title": "test-value",
                        "readOnlyHint": True,
                        "destructiveHint": True,
                        "idempotentHint": True,
                        "openWorldHint": True,
                    },
                    "_meta": {"key": {}},
                }
            ],
            "tool_approval_statuses": [
                {
                    "tool_id": "test-value",
                    "state": "up_to_date",
                    "approval_policy": "auto_approved",
                    "approved_definition": {
                        "description": "test-value",
                        "input_schema": {"key": {}},
                    },
                }
            ],
            "error_message": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.mcp_servers.tools

    result = service.list(mcp_server_id="test-value", environment="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/mcp-servers/test-value/tools"
    assert captured.query.get("environment") == ["test-value"]
    assert result is not None
