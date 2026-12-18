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
EXPECTED_REQUEST_TESTS = 4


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
            "auth_connections": [
                {
                    "name": "test-value",
                    "provider": "test-value",
                    "client_id": "test-value",
                    "token_url": "test-value",
                    "scopes": ["test-value"],
                    "extra_params": {"key": "test-value"},
                    "basic_auth_in_header": True,
                    "id": "test-value",
                    "status_detail": "test-value",
                    "status_updated_at": "test-value",
                    "custom_headers": {"key": "test-value"},
                    "auth_type": "oauth2_client_credentials",
                }
            ]
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).workspace.auth_connections

    result = service.list()

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/workspace/auth-connections"
    assert result is not None


def test_create_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "name": "test-value",
            "auth_type": "oauth2_client_credentials",
            "provider": "test-value",
            "client_id": "test-value",
            "token_url": "test-value",
            "scopes": ["test-value"],
            "extra_params": {"key": "test-value"},
            "basic_auth_in_header": True,
            "id": "test-value",
            "used_by": {},
            "status": "active",
            "status_detail": "test-value",
            "status_updated_at": "test-value",
            "custom_headers": {"key": "test-value"},
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).workspace.auth_connections

    result = service.create(
        request={
            "name": "test-value",
            "auth_type": "oauth2_client_credentials",
            "provider": "test-value",
            "client_id": "test-value",
            "token_url": "test-value",
            "scopes": ["test-value"],
            "extra_params": {"key": "test-value"},
            "basic_auth_in_header": True,
            "client_secret": "test-value",
            "custom_headers": {"key": "test-value"},
        }
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/workspace/auth-connections"
    assert captured.json_body == {
        "name": "test-value",
        "auth_type": "oauth2_client_credentials",
        "provider": "test-value",
        "client_id": "test-value",
        "token_url": "test-value",
        "scopes": ["test-value"],
        "extra_params": {"key": "test-value"},
        "basic_auth_in_header": True,
        "client_secret": "test-value",
        "custom_headers": {"key": "test-value"},
    }
    assert result is not None


def test_update_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "name": "test-value",
            "auth_type": "oauth2_client_credentials",
            "provider": "test-value",
            "client_id": "test-value",
            "token_url": "test-value",
            "scopes": ["test-value"],
            "extra_params": {"key": "test-value"},
            "basic_auth_in_header": True,
            "id": "test-value",
            "used_by": {},
            "status": "active",
            "status_detail": "test-value",
            "status_updated_at": "test-value",
            "custom_headers": {"key": "test-value"},
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).workspace.auth_connections

    result = service.update(
        auth_connection_id="test-value",
        request={
            "auth_type": "oauth2_client_credentials",
            "provider": "test-value",
            "client_id": "test-value",
            "scopes": ["test-value"],
            "extra_params": {"key": "test-value"},
            "basic_auth_in_header": True,
            "client_secret": "test-value",
            "custom_headers": {"key": "test-value"},
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PATCH"
    assert captured.path == "/v1/workspace/auth-connections/test-value"
    assert captured.json_body == {
        "auth_type": "oauth2_client_credentials",
        "provider": "test-value",
        "client_id": "test-value",
        "scopes": ["test-value"],
        "extra_params": {"key": "test-value"},
        "basic_auth_in_header": True,
        "client_secret": "test-value",
        "custom_headers": {"key": "test-value"},
    }
    assert result is not None


def test_delete_sends_real_wire_request(transport):
    stub = transport(200, {}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).workspace.auth_connections

    result = service.delete(auth_connection_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert captured.path == "/v1/workspace/auth-connections/test-value"
    assert result is not None
