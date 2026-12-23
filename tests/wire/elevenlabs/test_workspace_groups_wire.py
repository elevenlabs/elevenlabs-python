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


def test_list_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "key": {
                "name": "test-value",
                "id": "test-value",
                "members": ["test-value"],
                "permissions": ["text_to_speech"],
                "group_usage_limit": 1,
                "group_pvc_limit": 1,
                "group_concurrency_limit": 1,
                "group_dubbing_concurrency_limit": 1,
                "group_music_concurrency_limit": 1,
                "character_count": 1,
                "is_scim_synced": True,
                "scim_group": {
                    "scim_external_id": "test-value",
                    "display_name": "test-value",
                    "created_at_unix": 1,
                    "updated_at_unix": 1,
                    "seat_type": "workspace_admin",
                },
                "scim_frozen": True,
            }
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).workspace.groups

    result = service.list()

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/workspace/groups"
    assert result is not None


def test_search_sends_real_wire_request(transport):
    stub = transport(
        200,
        [{"name": "test-value", "id": "test-value", "members_emails": ["test-value"]}],
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).workspace.groups

    result = service.search(name="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/workspace/groups/search"
    assert captured.query.get("name") == ["test-value"]
    assert result is not None


def test_update_usage_limit_sends_real_wire_request(transport):
    stub = transport(200, {"status": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).workspace.groups

    result = service.update_usage_limit(group_id="test-value", usage_limit=0)

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PUT"
    assert captured.path == "/v1/workspace/groups/test-value/usage-limit"
    assert captured.json_body == {"usage_limit": 0}
    assert result is not None
