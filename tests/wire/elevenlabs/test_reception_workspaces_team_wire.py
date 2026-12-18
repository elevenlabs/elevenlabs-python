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


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "members": [
                {
                    "user_id": "test-value",
                    "email": "test-value",
                    "first_name": "test-value",
                    "is_owner": True,
                    "is_admin": True,
                    "picture_url": "test-value",
                    "is_suspended": True,
                }
            ],
            "invites": [
                {
                    "email": "test-value",
                    "seat_type": "workspace_admin",
                    "inviting_user_email": "test-value",
                    "created_at_unix": 1,
                }
            ],
            "max_team_members": 1,
            "seats_used": 1,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).reception.workspaces.team

    result = service.get(workspace_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/reception/reseller/workspaces/test-value/team"
    assert result is not None


def test_invite_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "members": [
                {
                    "user_id": "test-value",
                    "email": "test-value",
                    "first_name": "test-value",
                    "is_owner": True,
                    "is_admin": True,
                    "picture_url": "test-value",
                    "is_suspended": True,
                }
            ],
            "invites": [
                {
                    "email": "test-value",
                    "seat_type": "workspace_admin",
                    "inviting_user_email": "test-value",
                    "created_at_unix": 1,
                }
            ],
            "max_team_members": 1,
            "seats_used": 1,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).reception.workspaces.team

    result = service.invite(
        workspace_id="test-value",
        request={"email": "test-value", "role": "workspace_admin"},
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/reception/reseller/workspaces/test-value/team/invites"
    assert captured.json_body == {"email": "test-value", "role": "workspace_admin"}
    assert result is not None


def test_resend_invite_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "members": [
                {
                    "user_id": "test-value",
                    "email": "test-value",
                    "first_name": "test-value",
                    "is_owner": True,
                    "is_admin": True,
                    "picture_url": "test-value",
                    "is_suspended": True,
                }
            ],
            "invites": [
                {
                    "email": "test-value",
                    "seat_type": "workspace_admin",
                    "inviting_user_email": "test-value",
                    "created_at_unix": 1,
                }
            ],
            "max_team_members": 1,
            "seats_used": 1,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).reception.workspaces.team

    result = service.resend_invite(workspace_id="test-value", email="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert (
        captured.path
        == "/v1/reception/reseller/workspaces/test-value/team/invites/resend"
    )
    assert captured.json_body == {"email": "test-value"}
    assert result is not None


def test_revoke_invite_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "members": [
                {
                    "user_id": "test-value",
                    "email": "test-value",
                    "first_name": "test-value",
                    "is_owner": True,
                    "is_admin": True,
                    "picture_url": "test-value",
                    "is_suspended": True,
                }
            ],
            "invites": [
                {
                    "email": "test-value",
                    "seat_type": "workspace_admin",
                    "inviting_user_email": "test-value",
                    "created_at_unix": 1,
                }
            ],
            "max_team_members": 1,
            "seats_used": 1,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).reception.workspaces.team

    result = service.revoke_invite(workspace_id="test-value", email="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert (
        captured.path
        == "/v1/reception/reseller/workspaces/test-value/team/invites/revoke"
    )
    assert captured.json_body == {"email": "test-value"}
    assert result is not None


def test_remove_member_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "members": [
                {
                    "user_id": "test-value",
                    "email": "test-value",
                    "first_name": "test-value",
                    "is_owner": True,
                    "is_admin": True,
                    "picture_url": "test-value",
                    "is_suspended": True,
                }
            ],
            "invites": [
                {
                    "email": "test-value",
                    "seat_type": "workspace_admin",
                    "inviting_user_email": "test-value",
                    "created_at_unix": 1,
                }
            ],
            "max_team_members": 1,
            "seats_used": 1,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).reception.workspaces.team

    result = service.remove_member(workspace_id="test-value", user_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert (
        captured.path
        == "/v1/reception/reseller/workspaces/test-value/team/members/test-value"
    )
    assert result is not None
