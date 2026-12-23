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
            "results": [
                {
                    "id": "test-value",
                    "subject": "test-value",
                    "status": "open",
                    "priority": "low",
                    "requester": {
                        "id": "test-value",
                        "first_name": "test-value",
                        "last_name": "test-value",
                        "full_name": "test-value",
                        "email": "test-value",
                    },
                    "assignee": {
                        "type": "ai_agent",
                        "id": "test-value",
                        "name": "test-value",
                    },
                    "secondary_assignee": {
                        "type": "ai_agent",
                        "id": "test-value",
                        "name": "test-value",
                    },
                    "subscribers": [
                        {
                            "type": "human_agent",
                            "id": "test-value",
                            "name": "test-value",
                            "email": "test-value",
                        }
                    ],
                    "tag_ids": ["test-value"],
                    "sla": {
                        "metric": "first_response",
                        "duration_secs": 1,
                        "started_at_unix_secs": 1,
                        "due_at_unix_secs": 1,
                    },
                    "deadline_at_unix_secs": 1,
                    "created_at_unix_secs": 1,
                    "updated_at_unix_secs": 1,
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).customer_support.tickets

    result = service.list(
        page_size=1,
        cursor="test-value",
        search="test-value",
        status=["open"],
        priority=["low"],
        sla_status=["overdue"],
        deadline_status=["overdue"],
        requester_user_id=["test-value"],
        assignee_id=["test-value"],
        tag_ids=["test-value"],
        unassigned=True,
        sort_by="updated_at",
        sort_direction="asc",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/support/tickets"
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("cursor") == ["test-value"]
    assert captured.query.get("search") == ["test-value"]
    assert captured.query.get("status") == ["open"]
    assert captured.query.get("priority") == ["low"]
    assert captured.query.get("sla_status") == ["overdue"]
    assert captured.query.get("deadline_status") == ["overdue"]
    assert captured.query.get("requester_user_id") == ["test-value"]
    assert captured.query.get("assignee_id") == ["test-value"]
    assert captured.query.get("tag_ids") == ["test-value"]
    assert captured.query.get("unassigned") == ["true"]
    assert captured.query.get("sort_by") == ["updated_at"]
    assert captured.query.get("sort_direction") == ["asc"]
    assert result is not None


def test_create_sends_real_wire_request(transport):
    stub = transport(
        201,
        {
            "id": "test-value",
            "subject": "test-value",
            "description": "test-value",
            "status": "open",
            "priority": "low",
            "requester": {
                "id": "test-value",
                "first_name": "test-value",
                "last_name": "test-value",
                "full_name": "test-value",
                "email": "test-value",
            },
            "tag_ids": ["test-value"],
            "assignee": {"type": "ai_agent", "id": "test-value", "name": "test-value"},
            "secondary_assignee": {
                "type": "ai_agent",
                "id": "test-value",
                "name": "test-value",
            },
            "subscribers": [
                {
                    "type": "human_agent",
                    "id": "test-value",
                    "name": "test-value",
                    "email": "test-value",
                }
            ],
            "sla": {
                "metric": "first_response",
                "duration_secs": 1,
                "started_at_unix_secs": 1,
                "due_at_unix_secs": 1,
            },
            "deadline_at_unix_secs": 1,
            "created_at_unix_secs": 1,
            "updated_at_unix_secs": 1,
            "events": [
                {
                    "id": "test-value",
                    "visibility": "public",
                    "author": {
                        "id": "test-value",
                        "first_name": "test-value",
                        "last_name": "test-value",
                        "full_name": "test-value",
                        "email": "test-value",
                        "type": "requester",
                    },
                    "created_at_unix_secs": 1,
                    "type": "message",
                    "body": "test-value",
                }
            ],
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).customer_support.tickets

    result = service.create(
        requester={"type": "user_id", "value": "test-value"},
        author={"type": "requester"},
        subject="test-value",
        description="test-value",
        priority="low",
        deadline_at_unix_secs=1,
        tag_ids=["test-value"],
        assignee={"type": "ai_agent", "id": "test-value"},
        secondary_assignee={"type": "ai_agent", "id": "test-value"},
        subscribers=[{"type": "human_agent", "id": "test-value"}],
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/support/tickets"
    assert captured.json_body == {
        "requester": {"type": "user_id", "value": "test-value"},
        "author": {"type": "requester"},
        "subject": "test-value",
        "description": "test-value",
        "priority": "low",
        "deadline_at_unix_secs": 1,
        "tag_ids": ["test-value"],
        "assignee": {"type": "ai_agent", "id": "test-value"},
        "secondary_assignee": {"type": "ai_agent", "id": "test-value"},
        "subscribers": [{"type": "human_agent", "id": "test-value"}],
    }
    assert result is not None


def test_create_message_sends_real_wire_request(transport):
    stub = transport(
        201,
        {
            "ticket_id": "test-value",
            "event": {
                "id": "test-value",
                "visibility": "public",
                "author": {
                    "id": "test-value",
                    "first_name": "test-value",
                    "last_name": "test-value",
                    "full_name": "test-value",
                    "email": "test-value",
                    "type": "requester",
                },
                "created_at_unix_secs": 1,
                "type": "message",
                "body": "test-value",
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).customer_support.tickets

    result = service.create_message(
        ticket_id="test-value",
        author={"type": "requester"},
        body="test-value",
        visibility="public",
        status="open",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/support/tickets/test-value/messages"
    assert captured.json_body == {
        "author": {"type": "requester"},
        "body": "test-value",
        "visibility": "public",
        "status": "open",
    }
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "subject": "test-value",
            "description": "test-value",
            "status": "open",
            "priority": "low",
            "requester": {
                "id": "test-value",
                "first_name": "test-value",
                "last_name": "test-value",
                "full_name": "test-value",
                "email": "test-value",
            },
            "tag_ids": ["test-value"],
            "assignee": {"type": "ai_agent", "id": "test-value", "name": "test-value"},
            "secondary_assignee": {
                "type": "ai_agent",
                "id": "test-value",
                "name": "test-value",
            },
            "subscribers": [
                {
                    "type": "human_agent",
                    "id": "test-value",
                    "name": "test-value",
                    "email": "test-value",
                }
            ],
            "sla": {
                "metric": "first_response",
                "duration_secs": 1,
                "started_at_unix_secs": 1,
                "due_at_unix_secs": 1,
            },
            "deadline_at_unix_secs": 1,
            "created_at_unix_secs": 1,
            "updated_at_unix_secs": 1,
            "events": [
                {
                    "id": "test-value",
                    "visibility": "public",
                    "author": {
                        "id": "test-value",
                        "first_name": "test-value",
                        "last_name": "test-value",
                        "full_name": "test-value",
                        "email": "test-value",
                        "type": "requester",
                    },
                    "created_at_unix_secs": 1,
                    "type": "message",
                    "body": "test-value",
                }
            ],
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).customer_support.tickets

    result = service.get(ticket_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/support/tickets/test-value"
    assert result is not None


def test_update_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "subject": "test-value",
            "description": "test-value",
            "status": "open",
            "priority": "low",
            "requester": {
                "id": "test-value",
                "first_name": "test-value",
                "last_name": "test-value",
                "full_name": "test-value",
                "email": "test-value",
            },
            "tag_ids": ["test-value"],
            "assignee": {"type": "ai_agent", "id": "test-value", "name": "test-value"},
            "secondary_assignee": {
                "type": "ai_agent",
                "id": "test-value",
                "name": "test-value",
            },
            "subscribers": [
                {
                    "type": "human_agent",
                    "id": "test-value",
                    "name": "test-value",
                    "email": "test-value",
                }
            ],
            "sla": {
                "metric": "first_response",
                "duration_secs": 1,
                "started_at_unix_secs": 1,
                "due_at_unix_secs": 1,
            },
            "deadline_at_unix_secs": 1,
            "created_at_unix_secs": 1,
            "updated_at_unix_secs": 1,
            "events": [
                {
                    "id": "test-value",
                    "visibility": "public",
                    "author": {
                        "id": "test-value",
                        "first_name": "test-value",
                        "last_name": "test-value",
                        "full_name": "test-value",
                        "email": "test-value",
                        "type": "requester",
                    },
                    "created_at_unix_secs": 1,
                    "type": "message",
                    "body": "test-value",
                }
            ],
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).customer_support.tickets

    result = service.update(
        ticket_id="test-value",
        archived=True,
        subject="test-value",
        status="open",
        priority="low",
        deadline_at_unix_secs=1,
        tag_ids=["test-value"],
        assignee={"type": "ai_agent", "id": "test-value"},
        secondary_assignee={"type": "ai_agent", "id": "test-value"},
        subscribers=[{"type": "human_agent", "id": "test-value"}],
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PATCH"
    assert captured.path == "/v1/support/tickets/test-value"
    assert captured.json_body == {
        "archived": True,
        "subject": "test-value",
        "status": "open",
        "priority": "low",
        "deadline_at_unix_secs": 1,
        "tag_ids": ["test-value"],
        "assignee": {"type": "ai_agent", "id": "test-value"},
        "secondary_assignee": {"type": "ai_agent", "id": "test-value"},
        "subscribers": [{"type": "human_agent", "id": "test-value"}],
    }
    assert result is not None
