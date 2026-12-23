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
EXPECTED_REQUEST_TESTS = 11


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
            "issues": [
                {
                    "issue_id": "test-value",
                    "agentqa_ticket_id": "test-value",
                    "workspace_id": "test-value",
                    "owner_user_id": "test-value",
                    "agent_id": "test-value",
                    "needs_clustering": True,
                    "title": "test-value",
                    "issue_type": {},
                    "labels": ["test-value"],
                    "conversation_ids": ["test-value"],
                    "first_seen_unix_secs": 1,
                    "last_seen_unix_secs": 1,
                    "qa_comment": "test-value",
                    "comments": [
                        {
                            "comment": "test-value",
                            "created_at_unix_secs": 1,
                            "owner_user_id": "test-value",
                        }
                    ],
                    "ticket_comments": [
                        {
                            "comment": "test-value",
                            "created_at_unix_secs": 1,
                            "owner_user_id": "test-value",
                        }
                    ],
                    "turn_comments": [
                        {
                            "turn_index": 1,
                            "comment": "test-value",
                            "created_at_unix_secs": 1,
                            "owner_user_id": "test-value",
                        }
                    ],
                    "status": "open",
                    "priority": "low",
                    "priority_changes": [
                        {
                            "priority": "low",
                            "changed_by_user_id": "test-value",
                            "changed_at_unix_secs": 1,
                        }
                    ],
                    "status_changes": [
                        {
                            "status": "open",
                            "changed_by_user_id": "test-value",
                            "changed_at_unix_secs": 1,
                        }
                    ],
                    "merged_into_issue_id": "test-value",
                    "merged_into_ticket_id": "test-value",
                    "source": "qa",
                    "assignee_user_id": "test-value",
                    "created_at_unix_secs": 1,
                    "updated_at_unix_secs": 1,
                    "search_match": {
                        "field": "title",
                        "snippet": "test-value",
                        "highlight_start": 1,
                        "highlight_end": 1,
                        "turn_index": 1,
                    },
                }
            ],
            "agent_conversation_tickets": [
                {
                    "issue_id": "test-value",
                    "agentqa_ticket_id": "test-value",
                    "workspace_id": "test-value",
                    "owner_user_id": "test-value",
                    "agent_id": "test-value",
                    "needs_clustering": True,
                    "title": "test-value",
                    "issue_type": {},
                    "labels": ["test-value"],
                    "conversation_ids": ["test-value"],
                    "first_seen_unix_secs": 1,
                    "last_seen_unix_secs": 1,
                    "qa_comment": "test-value",
                    "comments": [
                        {
                            "comment": "test-value",
                            "created_at_unix_secs": 1,
                            "owner_user_id": "test-value",
                        }
                    ],
                    "ticket_comments": [
                        {
                            "comment": "test-value",
                            "created_at_unix_secs": 1,
                            "owner_user_id": "test-value",
                        }
                    ],
                    "turn_comments": [
                        {
                            "turn_index": 1,
                            "comment": "test-value",
                            "created_at_unix_secs": 1,
                            "owner_user_id": "test-value",
                        }
                    ],
                    "status": "open",
                    "priority": "low",
                    "priority_changes": [
                        {
                            "priority": "low",
                            "changed_by_user_id": "test-value",
                            "changed_at_unix_secs": 1,
                        }
                    ],
                    "status_changes": [
                        {
                            "status": "open",
                            "changed_by_user_id": "test-value",
                            "changed_at_unix_secs": 1,
                        }
                    ],
                    "merged_into_issue_id": "test-value",
                    "merged_into_ticket_id": "test-value",
                    "source": "qa",
                    "assignee_user_id": "test-value",
                    "created_at_unix_secs": 1,
                    "updated_at_unix_secs": 1,
                    "search_match": {
                        "field": "title",
                        "snippet": "test-value",
                        "highlight_start": 1,
                        "highlight_end": 1,
                        "turn_index": 1,
                    },
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.triage_tickets

    result = service.list(
        agent_id="test-value",
        page_size=1,
        conversation_id="test-value",
        status="open",
        sources=["qa"],
        priorities=["low"],
        sort_by="created_at",
        owner_user_id="test-value",
        assignee_user_id="test-value",
        label="test-value",
        merged_into_issue_id="test-value",
        merged_into_ticket_id="test-value",
        search="test-value",
        cursor="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/agents/test-value/triage-tickets"
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("conversation_id") == ["test-value"]
    assert captured.query.get("status") == ["open"]
    assert captured.query.get("sources") == ["qa"]
    assert captured.query.get("priorities") == ["low"]
    assert captured.query.get("sort_by") == ["created_at"]
    assert captured.query.get("owner_user_id") == ["test-value"]
    assert captured.query.get("assignee_user_id") == ["test-value"]
    assert captured.query.get("label") == ["test-value"]
    assert captured.query.get("merged_into_issue_id") == ["test-value"]
    assert captured.query.get("merged_into_ticket_id") == ["test-value"]
    assert captured.query.get("search") == ["test-value"]
    assert captured.query.get("cursor") == ["test-value"]
    assert result is not None


def test_create_manual_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "issue_id": "test-value",
            "agentqa_ticket_id": "test-value",
            "workspace_id": "test-value",
            "owner_user_id": "test-value",
            "agent_id": "test-value",
            "needs_clustering": True,
            "title": "test-value",
            "issue_type": {},
            "labels": ["test-value"],
            "conversation_ids": ["test-value"],
            "first_seen_unix_secs": 1,
            "last_seen_unix_secs": 1,
            "qa_comment": "test-value",
            "comments": [
                {
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "ticket_comments": [
                {
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "turn_comments": [
                {
                    "turn_index": 1,
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "status": "open",
            "priority": "low",
            "priority_changes": [
                {
                    "priority": "low",
                    "changed_by_user_id": "test-value",
                    "changed_at_unix_secs": 1,
                }
            ],
            "status_changes": [
                {
                    "status": "open",
                    "changed_by_user_id": "test-value",
                    "changed_at_unix_secs": 1,
                }
            ],
            "merged_into_issue_id": "test-value",
            "merged_into_ticket_id": "test-value",
            "source": "qa",
            "assignee_user_id": "test-value",
            "created_at_unix_secs": 1,
            "updated_at_unix_secs": 1,
            "search_match": {
                "field": "title",
                "snippet": "test-value",
                "highlight_start": 1,
                "highlight_end": 1,
                "turn_index": 1,
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.triage_tickets

    result = service.create_manual(
        agent_id="test-value",
        request={"title": "test-value", "qa_comment": "test-value", "priority": "low"},
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/agents/test-value/triage-tickets"
    assert captured.json_body == {
        "title": "test-value",
        "qa_comment": "test-value",
        "priority": "low",
    }
    assert result is not None


def test_list_for_workspace_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "issues": [
                {
                    "issue_id": "test-value",
                    "agentqa_ticket_id": "test-value",
                    "workspace_id": "test-value",
                    "owner_user_id": "test-value",
                    "agent_id": "test-value",
                    "needs_clustering": True,
                    "title": "test-value",
                    "issue_type": {},
                    "labels": ["test-value"],
                    "conversation_ids": ["test-value"],
                    "first_seen_unix_secs": 1,
                    "last_seen_unix_secs": 1,
                    "qa_comment": "test-value",
                    "comments": [
                        {
                            "comment": "test-value",
                            "created_at_unix_secs": 1,
                            "owner_user_id": "test-value",
                        }
                    ],
                    "ticket_comments": [
                        {
                            "comment": "test-value",
                            "created_at_unix_secs": 1,
                            "owner_user_id": "test-value",
                        }
                    ],
                    "turn_comments": [
                        {
                            "turn_index": 1,
                            "comment": "test-value",
                            "created_at_unix_secs": 1,
                            "owner_user_id": "test-value",
                        }
                    ],
                    "status": "open",
                    "priority": "low",
                    "priority_changes": [
                        {
                            "priority": "low",
                            "changed_by_user_id": "test-value",
                            "changed_at_unix_secs": 1,
                        }
                    ],
                    "status_changes": [
                        {
                            "status": "open",
                            "changed_by_user_id": "test-value",
                            "changed_at_unix_secs": 1,
                        }
                    ],
                    "merged_into_issue_id": "test-value",
                    "merged_into_ticket_id": "test-value",
                    "source": "qa",
                    "assignee_user_id": "test-value",
                    "created_at_unix_secs": 1,
                    "updated_at_unix_secs": 1,
                    "search_match": {
                        "field": "title",
                        "snippet": "test-value",
                        "highlight_start": 1,
                        "highlight_end": 1,
                        "turn_index": 1,
                    },
                }
            ],
            "agent_conversation_tickets": [
                {
                    "issue_id": "test-value",
                    "agentqa_ticket_id": "test-value",
                    "workspace_id": "test-value",
                    "owner_user_id": "test-value",
                    "agent_id": "test-value",
                    "needs_clustering": True,
                    "title": "test-value",
                    "issue_type": {},
                    "labels": ["test-value"],
                    "conversation_ids": ["test-value"],
                    "first_seen_unix_secs": 1,
                    "last_seen_unix_secs": 1,
                    "qa_comment": "test-value",
                    "comments": [
                        {
                            "comment": "test-value",
                            "created_at_unix_secs": 1,
                            "owner_user_id": "test-value",
                        }
                    ],
                    "ticket_comments": [
                        {
                            "comment": "test-value",
                            "created_at_unix_secs": 1,
                            "owner_user_id": "test-value",
                        }
                    ],
                    "turn_comments": [
                        {
                            "turn_index": 1,
                            "comment": "test-value",
                            "created_at_unix_secs": 1,
                            "owner_user_id": "test-value",
                        }
                    ],
                    "status": "open",
                    "priority": "low",
                    "priority_changes": [
                        {
                            "priority": "low",
                            "changed_by_user_id": "test-value",
                            "changed_at_unix_secs": 1,
                        }
                    ],
                    "status_changes": [
                        {
                            "status": "open",
                            "changed_by_user_id": "test-value",
                            "changed_at_unix_secs": 1,
                        }
                    ],
                    "merged_into_issue_id": "test-value",
                    "merged_into_ticket_id": "test-value",
                    "source": "qa",
                    "assignee_user_id": "test-value",
                    "created_at_unix_secs": 1,
                    "updated_at_unix_secs": 1,
                    "search_match": {
                        "field": "title",
                        "snippet": "test-value",
                        "highlight_start": 1,
                        "highlight_end": 1,
                        "turn_index": 1,
                    },
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.triage_tickets

    result = service.list_for_workspace(
        page_size=1,
        agent_id="test-value",
        conversation_id="test-value",
        status="open",
        sources=["qa"],
        priorities=["low"],
        sort_by="created_at",
        owner_user_id="test-value",
        assignee_user_id="test-value",
        label="test-value",
        merged_into_issue_id="test-value",
        merged_into_ticket_id="test-value",
        search="test-value",
        cursor="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/triage-tickets"
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("agent_id") == ["test-value"]
    assert captured.query.get("conversation_id") == ["test-value"]
    assert captured.query.get("status") == ["open"]
    assert captured.query.get("sources") == ["qa"]
    assert captured.query.get("priorities") == ["low"]
    assert captured.query.get("sort_by") == ["created_at"]
    assert captured.query.get("owner_user_id") == ["test-value"]
    assert captured.query.get("assignee_user_id") == ["test-value"]
    assert captured.query.get("label") == ["test-value"]
    assert captured.query.get("merged_into_issue_id") == ["test-value"]
    assert captured.query.get("merged_into_ticket_id") == ["test-value"]
    assert captured.query.get("search") == ["test-value"]
    assert captured.query.get("cursor") == ["test-value"]
    assert result is not None


def test_create_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "issue_id": "test-value",
            "agentqa_ticket_id": "test-value",
            "workspace_id": "test-value",
            "owner_user_id": "test-value",
            "agent_id": "test-value",
            "needs_clustering": True,
            "title": "test-value",
            "issue_type": {},
            "labels": ["test-value"],
            "conversation_ids": ["test-value"],
            "first_seen_unix_secs": 1,
            "last_seen_unix_secs": 1,
            "qa_comment": "test-value",
            "comments": [
                {
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "ticket_comments": [
                {
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "turn_comments": [
                {
                    "turn_index": 1,
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "status": "open",
            "priority": "low",
            "priority_changes": [
                {
                    "priority": "low",
                    "changed_by_user_id": "test-value",
                    "changed_at_unix_secs": 1,
                }
            ],
            "status_changes": [
                {
                    "status": "open",
                    "changed_by_user_id": "test-value",
                    "changed_at_unix_secs": 1,
                }
            ],
            "merged_into_issue_id": "test-value",
            "merged_into_ticket_id": "test-value",
            "source": "qa",
            "assignee_user_id": "test-value",
            "created_at_unix_secs": 1,
            "updated_at_unix_secs": 1,
            "search_match": {
                "field": "title",
                "snippet": "test-value",
                "highlight_start": 1,
                "highlight_end": 1,
                "turn_index": 1,
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.triage_tickets

    result = service.create(
        request={
            "conversation_id": "test-value",
            "title": "test-value",
            "qa_comment": "test-value",
            "turn_comments": [{"turn_index": 0, "comment": "test-value"}],
            "priority": "low",
        }
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/triage-tickets"
    assert captured.json_body == {
        "conversation_id": "test-value",
        "title": "test-value",
        "qa_comment": "test-value",
        "turn_comments": [{"turn_index": 0, "comment": "test-value"}],
        "priority": "low",
    }
    assert result is not None


def test_list_assignable_users_sends_real_wire_request(transport):
    stub = transport(
        200,
        [
            {
                "user_id": "test-value",
                "email": "test-value",
                "first_name": "test-value",
                "is_service_account": True,
                "has_access": True,
            }
        ],
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.triage_tickets

    result = service.list_assignable_users(agent_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert (
        captured.path == "/v1/convai/agents/test-value/triage-tickets/assignable-users"
    )
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "issue_id": "test-value",
            "agentqa_ticket_id": "test-value",
            "workspace_id": "test-value",
            "owner_user_id": "test-value",
            "agent_id": "test-value",
            "needs_clustering": True,
            "title": "test-value",
            "issue_type": {},
            "labels": ["test-value"],
            "conversation_ids": ["test-value"],
            "first_seen_unix_secs": 1,
            "last_seen_unix_secs": 1,
            "qa_comment": "test-value",
            "comments": [
                {
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "ticket_comments": [
                {
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "turn_comments": [
                {
                    "turn_index": 1,
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "status": "open",
            "priority": "low",
            "priority_changes": [
                {
                    "priority": "low",
                    "changed_by_user_id": "test-value",
                    "changed_at_unix_secs": 1,
                }
            ],
            "status_changes": [
                {
                    "status": "open",
                    "changed_by_user_id": "test-value",
                    "changed_at_unix_secs": 1,
                }
            ],
            "merged_into_issue_id": "test-value",
            "merged_into_ticket_id": "test-value",
            "source": "qa",
            "assignee_user_id": "test-value",
            "created_at_unix_secs": 1,
            "updated_at_unix_secs": 1,
            "search_match": {
                "field": "title",
                "snippet": "test-value",
                "highlight_start": 1,
                "highlight_end": 1,
                "turn_index": 1,
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.triage_tickets

    result = service.get(agentqa_ticket_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/triage-tickets/test-value"
    assert result is not None


def test_update_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "issue_id": "test-value",
            "agentqa_ticket_id": "test-value",
            "workspace_id": "test-value",
            "owner_user_id": "test-value",
            "agent_id": "test-value",
            "needs_clustering": True,
            "title": "test-value",
            "issue_type": {},
            "labels": ["test-value"],
            "conversation_ids": ["test-value"],
            "first_seen_unix_secs": 1,
            "last_seen_unix_secs": 1,
            "qa_comment": "test-value",
            "comments": [
                {
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "ticket_comments": [
                {
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "turn_comments": [
                {
                    "turn_index": 1,
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "status": "open",
            "priority": "low",
            "priority_changes": [
                {
                    "priority": "low",
                    "changed_by_user_id": "test-value",
                    "changed_at_unix_secs": 1,
                }
            ],
            "status_changes": [
                {
                    "status": "open",
                    "changed_by_user_id": "test-value",
                    "changed_at_unix_secs": 1,
                }
            ],
            "merged_into_issue_id": "test-value",
            "merged_into_ticket_id": "test-value",
            "source": "qa",
            "assignee_user_id": "test-value",
            "created_at_unix_secs": 1,
            "updated_at_unix_secs": 1,
            "search_match": {
                "field": "title",
                "snippet": "test-value",
                "highlight_start": 1,
                "highlight_end": 1,
                "turn_index": 1,
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.triage_tickets

    result = service.update(
        agentqa_ticket_id="test-value",
        request={
            "title": "test-value",
            "qa_comment": "test-value",
            "status": "open",
            "assignee_user_id": "test-value",
            "priority": "low",
            "labels": ["test-value"],
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PATCH"
    assert captured.path == "/v1/convai/triage-tickets/test-value"
    assert captured.json_body == {
        "title": "test-value",
        "qa_comment": "test-value",
        "status": "open",
        "assignee_user_id": "test-value",
        "priority": "low",
        "labels": ["test-value"],
    }
    assert result is not None


def test_delete_sends_real_wire_request(transport):
    stub = transport(204, None, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.triage_tickets

    service.delete(agentqa_ticket_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert captured.path == "/v1/convai/triage-tickets/test-value"


def test_add_comment_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "issue_id": "test-value",
            "agentqa_ticket_id": "test-value",
            "workspace_id": "test-value",
            "owner_user_id": "test-value",
            "agent_id": "test-value",
            "needs_clustering": True,
            "title": "test-value",
            "issue_type": {},
            "labels": ["test-value"],
            "conversation_ids": ["test-value"],
            "first_seen_unix_secs": 1,
            "last_seen_unix_secs": 1,
            "qa_comment": "test-value",
            "comments": [
                {
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "ticket_comments": [
                {
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "turn_comments": [
                {
                    "turn_index": 1,
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "status": "open",
            "priority": "low",
            "priority_changes": [
                {
                    "priority": "low",
                    "changed_by_user_id": "test-value",
                    "changed_at_unix_secs": 1,
                }
            ],
            "status_changes": [
                {
                    "status": "open",
                    "changed_by_user_id": "test-value",
                    "changed_at_unix_secs": 1,
                }
            ],
            "merged_into_issue_id": "test-value",
            "merged_into_ticket_id": "test-value",
            "source": "qa",
            "assignee_user_id": "test-value",
            "created_at_unix_secs": 1,
            "updated_at_unix_secs": 1,
            "search_match": {
                "field": "title",
                "snippet": "test-value",
                "highlight_start": 1,
                "highlight_end": 1,
                "turn_index": 1,
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.triage_tickets

    result = service.add_comment(
        agentqa_ticket_id="test-value", request={"comment": "test-value"}
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/triage-tickets/test-value/comments"
    assert captured.json_body == {"comment": "test-value"}
    assert result is not None


def test_merge_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "issue_id": "test-value",
            "agentqa_ticket_id": "test-value",
            "workspace_id": "test-value",
            "owner_user_id": "test-value",
            "agent_id": "test-value",
            "needs_clustering": True,
            "title": "test-value",
            "issue_type": {},
            "labels": ["test-value"],
            "conversation_ids": ["test-value"],
            "first_seen_unix_secs": 1,
            "last_seen_unix_secs": 1,
            "qa_comment": "test-value",
            "comments": [
                {
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "ticket_comments": [
                {
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "turn_comments": [
                {
                    "turn_index": 1,
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "status": "open",
            "priority": "low",
            "priority_changes": [
                {
                    "priority": "low",
                    "changed_by_user_id": "test-value",
                    "changed_at_unix_secs": 1,
                }
            ],
            "status_changes": [
                {
                    "status": "open",
                    "changed_by_user_id": "test-value",
                    "changed_at_unix_secs": 1,
                }
            ],
            "merged_into_issue_id": "test-value",
            "merged_into_ticket_id": "test-value",
            "source": "qa",
            "assignee_user_id": "test-value",
            "created_at_unix_secs": 1,
            "updated_at_unix_secs": 1,
            "search_match": {
                "field": "title",
                "snippet": "test-value",
                "highlight_start": 1,
                "highlight_end": 1,
                "turn_index": 1,
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.triage_tickets

    result = service.merge(
        agentqa_ticket_id="test-value",
        request={
            "source_issue_ids": ["test-value"],
            "source_ticket_ids": ["test-value"],
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/triage-tickets/test-value/merge"
    assert captured.json_body == {
        "source_issue_ids": ["test-value"],
        "source_ticket_ids": ["test-value"],
    }
    assert result is not None


def test_add_turn_comment_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "issue_id": "test-value",
            "agentqa_ticket_id": "test-value",
            "workspace_id": "test-value",
            "owner_user_id": "test-value",
            "agent_id": "test-value",
            "needs_clustering": True,
            "title": "test-value",
            "issue_type": {},
            "labels": ["test-value"],
            "conversation_ids": ["test-value"],
            "first_seen_unix_secs": 1,
            "last_seen_unix_secs": 1,
            "qa_comment": "test-value",
            "comments": [
                {
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "ticket_comments": [
                {
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "turn_comments": [
                {
                    "turn_index": 1,
                    "comment": "test-value",
                    "created_at_unix_secs": 1,
                    "owner_user_id": "test-value",
                }
            ],
            "status": "open",
            "priority": "low",
            "priority_changes": [
                {
                    "priority": "low",
                    "changed_by_user_id": "test-value",
                    "changed_at_unix_secs": 1,
                }
            ],
            "status_changes": [
                {
                    "status": "open",
                    "changed_by_user_id": "test-value",
                    "changed_at_unix_secs": 1,
                }
            ],
            "merged_into_issue_id": "test-value",
            "merged_into_ticket_id": "test-value",
            "source": "qa",
            "assignee_user_id": "test-value",
            "created_at_unix_secs": 1,
            "updated_at_unix_secs": 1,
            "search_match": {
                "field": "title",
                "snippet": "test-value",
                "highlight_start": 1,
                "highlight_end": 1,
                "turn_index": 1,
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.triage_tickets

    result = service.add_turn_comment(
        agentqa_ticket_id="test-value",
        request={"turn_index": 0, "comment": "test-value"},
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/triage-tickets/test-value/turn-comments"
    assert captured.json_body == {"turn_index": 0, "comment": "test-value"}
    assert result is not None
