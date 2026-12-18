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
EXPECTED_REQUEST_TESTS = 8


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
            "analysis_items": [
                {
                    "id": "test-value",
                    "definition": {
                        "name": "test-value",
                        "conversation_goal_prompt": "test-value",
                        "use_knowledge_base": True,
                        "kind": "evaluation",
                    },
                    "access_info": {
                        "is_creator": True,
                        "creator_name": "test-value",
                        "creator_email": "test-value",
                        "role": "admin",
                    },
                    "created_at_unix_secs": 1,
                    "updated_at_unix_secs": 1,
                    "current_version_id": "test-value",
                    "legacy_source_id": "test-value",
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.analysis_items

    result = service.list(
        search="test-value",
        page_size=1,
        kind="evaluation",
        analysis_item_ids=["test-value"],
        created_by_user_id="test-value",
        sort_direction="asc",
        cursor="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/analysis-items"
    assert captured.query.get("search") == ["test-value"]
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("kind") == ["evaluation"]
    assert captured.query.get("analysis_item_ids") == ["test-value"]
    assert captured.query.get("created_by_user_id") == ["test-value"]
    assert captured.query.get("sort_direction") == ["asc"]
    assert captured.query.get("cursor") == ["test-value"]
    assert result is not None


def test_create_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "definition": {
                "name": "test-value",
                "conversation_goal_prompt": "test-value",
                "use_knowledge_base": True,
                "kind": "evaluation",
            },
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
            "created_at_unix_secs": 1,
            "updated_at_unix_secs": 1,
            "current_version_id": "test-value",
            "legacy_source_id": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.analysis_items

    result = service.create(
        request={
            "name": "test-value",
            "source": "user",
            "llm": "gpt-4o-mini",
            "kind": "evaluation",
            "conversation_goal_prompt": "test-value",
            "use_knowledge_base": True,
            "scoring": {"mode": "binary"},
        }
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/analysis-items"
    assert captured.json_body == {
        "name": "test-value",
        "source": "user",
        "llm": "gpt-4o-mini",
        "kind": "evaluation",
        "conversation_goal_prompt": "test-value",
        "use_knowledge_base": True,
        "scoring": {"mode": "binary"},
    }
    assert result is not None


def test_update_attachments_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "results": [
                {
                    "status": "success",
                    "data": {
                        "agent_id": "test-value",
                        "branch_id": "test-value",
                        "action": "attach",
                        "changed": True,
                    },
                }
            ]
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.analysis_items

    result = service.update_attachments(
        analysis_item_id="test-value",
        source="user",
        attach=[{"agent_id": "test-value", "branch_id": "test-value"}],
        detach=[{"agent_id": "test-value", "branch_id": "test-value"}],
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PATCH"
    assert captured.path == "/v1/convai/analysis-items/test-value/attachments"
    assert captured.json_body == {
        "source": "user",
        "attach": [{"agent_id": "test-value", "branch_id": "test-value"}],
        "detach": [{"agent_id": "test-value", "branch_id": "test-value"}],
    }
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "definition": {
                "name": "test-value",
                "conversation_goal_prompt": "test-value",
                "use_knowledge_base": True,
                "kind": "evaluation",
            },
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
            "created_at_unix_secs": 1,
            "updated_at_unix_secs": 1,
            "current_version_id": "test-value",
            "legacy_source_id": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.analysis_items

    result = service.get(analysis_item_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/analysis-items/test-value"
    assert result is not None


def test_update_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "definition": {
                "name": "test-value",
                "conversation_goal_prompt": "test-value",
                "use_knowledge_base": True,
                "kind": "evaluation",
            },
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
            "created_at_unix_secs": 1,
            "updated_at_unix_secs": 1,
            "current_version_id": "test-value",
            "legacy_source_id": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.analysis_items

    result = service.update(
        analysis_item_id="test-value",
        request={
            "name": "test-value",
            "source": "user",
            "llm": "gpt-4o-mini",
            "kind": "evaluation",
            "conversation_goal_prompt": "test-value",
            "use_knowledge_base": True,
            "scoring": {"mode": "binary"},
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PATCH"
    assert captured.path == "/v1/convai/analysis-items/test-value"
    assert captured.json_body == {
        "name": "test-value",
        "source": "user",
        "llm": "gpt-4o-mini",
        "kind": "evaluation",
        "conversation_goal_prompt": "test-value",
        "use_knowledge_base": True,
        "scoring": {"mode": "binary"},
    }
    assert result is not None


def test_delete_sends_real_wire_request(transport):
    stub = transport(200, {}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.analysis_items

    result = service.delete(analysis_item_id="test-value", force=True)

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert captured.path == "/v1/convai/analysis-items/test-value"
    assert captured.query.get("force") == ["true"]
    assert result is not None


def test_list_versions_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "versions": [
                {
                    "id": "test-value",
                    "version_number": 1,
                    "created_at_unix_secs": 1,
                    "definition": {
                        "name": "test-value",
                        "conversation_goal_prompt": "test-value",
                        "use_knowledge_base": True,
                        "kind": "evaluation",
                    },
                }
            ],
            "current_version_id": "test-value",
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.analysis_items

    result = service.list_versions(
        analysis_item_id="test-value", page_size=1, cursor="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/analysis-items/test-value/versions"
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("cursor") == ["test-value"]
    assert result is not None


def test_copy_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "definition": {
                "name": "test-value",
                "conversation_goal_prompt": "test-value",
                "use_knowledge_base": True,
                "kind": "evaluation",
            },
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
            "created_at_unix_secs": 1,
            "updated_at_unix_secs": 1,
            "current_version_id": "test-value",
            "legacy_source_id": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.analysis_items

    result = service.copy(analysis_item_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/analysis-items/test-value/copy"
    assert result is not None
