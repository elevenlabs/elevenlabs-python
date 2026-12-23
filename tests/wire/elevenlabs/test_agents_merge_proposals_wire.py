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
EXPECTED_REQUEST_TESTS = 7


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
                    "agent_id": "test-value",
                    "source_branch_id": "test-value",
                    "target_branch_id": "test-value",
                    "source_tip_version_id_at_creation": "test-value",
                    "title": "test-value",
                    "description": "test-value",
                    "requested_reviewer_user_ids": ["test-value"],
                    "reviews": [
                        {
                            "user_id": "test-value",
                            "state": "approved",
                            "submitted_at": 1,
                            "comment": "test-value",
                        }
                    ],
                    "comments": [
                        {
                            "id": "test-value",
                            "user_id": "test-value",
                            "body": "test-value",
                            "created_at": 1,
                        }
                    ],
                    "outcome": {"status": "open"},
                    "created_at": 1,
                    "updated_at": 1,
                    "author_user_id": "test-value",
                    "access_info": {
                        "is_creator": True,
                        "creator_name": "test-value",
                        "creator_email": "test-value",
                        "role": "admin",
                    },
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.merge_proposals

    result = service.list(
        agent_id="test-value",
        status="open",
        source_branch_id="test-value",
        target_branch_id="test-value",
        search="test-value",
        page_size=1,
        cursor="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/agents/test-value/merge-proposals"
    assert captured.query.get("status") == ["open"]
    assert captured.query.get("source_branch_id") == ["test-value"]
    assert captured.query.get("target_branch_id") == ["test-value"]
    assert captured.query.get("search") == ["test-value"]
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("cursor") == ["test-value"]
    assert result is not None


def test_create_sends_real_wire_request(transport):
    stub = transport(
        200, {"created_merge_proposal_id": "test-value"}, "application/json"
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.merge_proposals

    result = service.create(
        agent_id="test-value",
        source_branch_id="test-value",
        target_branch_id="test-value",
        title="test-value",
        description="test-value",
        requested_reviewer_user_ids=["test-value"],
        issue_id="test-value",
        triage_ticket_id="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/agents/test-value/merge-proposals"
    assert captured.json_body == {
        "source_branch_id": "test-value",
        "target_branch_id": "test-value",
        "title": "test-value",
        "description": "test-value",
        "requested_reviewer_user_ids": ["test-value"],
        "issue_id": "test-value",
        "triage_ticket_id": "test-value",
    }
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "agent_id": "test-value",
            "source_branch_id": "test-value",
            "target_branch_id": "test-value",
            "source_tip_version_id_at_creation": "test-value",
            "title": "test-value",
            "description": "test-value",
            "requested_reviewer_user_ids": ["test-value"],
            "reviews": [
                {
                    "user_id": "test-value",
                    "state": "approved",
                    "submitted_at": 1,
                    "comment": "test-value",
                    "reviewer_role": "admin",
                }
            ],
            "comments": [
                {
                    "id": "test-value",
                    "user_id": "test-value",
                    "body": "test-value",
                    "created_at": 1,
                }
            ],
            "outcome": {"status": "open"},
            "created_at": 1,
            "updated_at": 1,
            "author_user_id": "test-value",
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.merge_proposals

    result = service.get(agent_id="test-value", merge_proposal_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/agents/test-value/merge-proposals/test-value"
    assert result is not None


def test_update_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "agent_id": "test-value",
            "source_branch_id": "test-value",
            "target_branch_id": "test-value",
            "source_tip_version_id_at_creation": "test-value",
            "title": "test-value",
            "description": "test-value",
            "requested_reviewer_user_ids": ["test-value"],
            "reviews": [
                {
                    "user_id": "test-value",
                    "state": "approved",
                    "submitted_at": 1,
                    "comment": "test-value",
                    "reviewer_role": "admin",
                }
            ],
            "comments": [
                {
                    "id": "test-value",
                    "user_id": "test-value",
                    "body": "test-value",
                    "created_at": 1,
                }
            ],
            "outcome": {"status": "open"},
            "created_at": 1,
            "updated_at": 1,
            "author_user_id": "test-value",
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.merge_proposals

    result = service.update(
        agent_id="test-value",
        merge_proposal_id="test-value",
        title="test-value",
        description="test-value",
        requested_reviewer_user_ids=["test-value"],
        close=True,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PATCH"
    assert captured.path == "/v1/convai/agents/test-value/merge-proposals/test-value"
    assert captured.json_body == {
        "title": "test-value",
        "description": "test-value",
        "requested_reviewer_user_ids": ["test-value"],
        "close": True,
    }
    assert result is not None


def test_submit_review_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "agent_id": "test-value",
            "source_branch_id": "test-value",
            "target_branch_id": "test-value",
            "source_tip_version_id_at_creation": "test-value",
            "title": "test-value",
            "description": "test-value",
            "requested_reviewer_user_ids": ["test-value"],
            "reviews": [
                {
                    "user_id": "test-value",
                    "state": "approved",
                    "submitted_at": 1,
                    "comment": "test-value",
                    "reviewer_role": "admin",
                }
            ],
            "comments": [
                {
                    "id": "test-value",
                    "user_id": "test-value",
                    "body": "test-value",
                    "created_at": 1,
                }
            ],
            "outcome": {"status": "open"},
            "created_at": 1,
            "updated_at": 1,
            "author_user_id": "test-value",
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.merge_proposals

    result = service.submit_review(
        agent_id="test-value",
        merge_proposal_id="test-value",
        state="approved",
        comment="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert (
        captured.path
        == "/v1/convai/agents/test-value/merge-proposals/test-value/reviews"
    )
    assert captured.json_body == {"state": "approved", "comment": "test-value"}
    assert result is not None


def test_add_comment_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "agent_id": "test-value",
            "source_branch_id": "test-value",
            "target_branch_id": "test-value",
            "source_tip_version_id_at_creation": "test-value",
            "title": "test-value",
            "description": "test-value",
            "requested_reviewer_user_ids": ["test-value"],
            "reviews": [
                {
                    "user_id": "test-value",
                    "state": "approved",
                    "submitted_at": 1,
                    "comment": "test-value",
                    "reviewer_role": "admin",
                }
            ],
            "comments": [
                {
                    "id": "test-value",
                    "user_id": "test-value",
                    "body": "test-value",
                    "created_at": 1,
                }
            ],
            "outcome": {"status": "open"},
            "created_at": 1,
            "updated_at": 1,
            "author_user_id": "test-value",
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.merge_proposals

    result = service.add_comment(
        agent_id="test-value", merge_proposal_id="test-value", body="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert (
        captured.path
        == "/v1/convai/agents/test-value/merge-proposals/test-value/comments"
    )
    assert captured.json_body == {"body": "test-value"}
    assert result is not None


def test_merge_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "agent_id": "test-value",
            "source_branch_id": "test-value",
            "target_branch_id": "test-value",
            "source_tip_version_id_at_creation": "test-value",
            "title": "test-value",
            "description": "test-value",
            "requested_reviewer_user_ids": ["test-value"],
            "reviews": [
                {
                    "user_id": "test-value",
                    "state": "approved",
                    "submitted_at": 1,
                    "comment": "test-value",
                    "reviewer_role": "admin",
                }
            ],
            "comments": [
                {
                    "id": "test-value",
                    "user_id": "test-value",
                    "body": "test-value",
                    "created_at": 1,
                }
            ],
            "outcome": {"status": "open"},
            "created_at": 1,
            "updated_at": 1,
            "author_user_id": "test-value",
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.merge_proposals

    result = service.merge(
        agent_id="test-value",
        merge_proposal_id="test-value",
        archive_source_branch=True,
        force=True,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert (
        captured.path == "/v1/convai/agents/test-value/merge-proposals/test-value/merge"
    )
    assert captured.json_body == {"archive_source_branch": True, "force": True}
    assert result is not None
