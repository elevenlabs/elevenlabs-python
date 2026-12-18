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


def test_create_sends_real_wire_request(transport):
    stub = transport(200, {"id": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.tests

    result = service.create(
        request={
            "from_conversation_metadata": {
                "conversation_id": "test-value",
                "agent_id": "test-value",
                "branch_id": "test-value",
                "workflow_node_id": "test-value",
            },
            "dynamic_variables": {"key": {}},
            "chat_history": [
                {
                    "role": "user",
                    "message": "test-value",
                    "llm_override": "test-value",
                    "producing_llm": "test-value",
                    "time_in_call_secs": 1,
                    "interrupted": True,
                    "ignored_as_backchannel": True,
                    "original_message": "test-value",
                    "source_event_id": 1,
                    "used_static_kb_document_ids": ["test-value"],
                    "user_identifier": "test-value",
                    "id": "test-value",
                    "created_at_unix_ms": 1,
                }
            ],
            "conversation_initiation_source": "unknown",
            "environment": "test-value",
            "type": "llm",
            "success_condition": "test-value",
            "success_examples": [{"response": "test-value", "type": "success"}],
            "failure_examples": [{"response": "test-value", "type": "failure"}],
            "name": "test-value",
            "parent_folder_id": "test-value",
        }
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/agent-testing/create"
    assert captured.json_body == {
        "from_conversation_metadata": {
            "conversation_id": "test-value",
            "agent_id": "test-value",
            "branch_id": "test-value",
            "workflow_node_id": "test-value",
        },
        "dynamic_variables": {"key": {}},
        "chat_history": [
            {
                "role": "user",
                "message": "test-value",
                "llm_override": "test-value",
                "producing_llm": "test-value",
                "time_in_call_secs": 1,
                "interrupted": True,
                "ignored_as_backchannel": True,
                "original_message": "test-value",
                "source_event_id": 1,
                "used_static_kb_document_ids": ["test-value"],
                "user_identifier": "test-value",
                "id": "test-value",
                "created_at_unix_ms": 1,
            }
        ],
        "conversation_initiation_source": "unknown",
        "environment": "test-value",
        "type": "llm",
        "success_condition": "test-value",
        "success_examples": [{"response": "test-value", "type": "success"}],
        "failure_examples": [{"response": "test-value", "type": "failure"}],
        "name": "test-value",
        "parent_folder_id": "test-value",
    }
    assert result is not None


def test_move_sends_real_wire_request(transport):
    stub = transport(200, {}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.tests

    result = service.move(entity_ids=["test-value"], move_to="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/agent-testing/bulk-move"
    assert captured.json_body == {"entity_ids": ["test-value"], "move_to": "test-value"}
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
            },
            "from_conversation_metadata": {
                "conversation_id": "test-value",
                "agent_id": "test-value",
                "branch_id": "test-value",
                "workflow_node_id": "test-value",
            },
            "dynamic_variables": {"key": {}},
            "chat_history": [
                {
                    "role": "user",
                    "message": "test-value",
                    "llm_override": "test-value",
                    "producing_llm": "test-value",
                    "time_in_call_secs": 1,
                    "interrupted": True,
                    "ignored_as_backchannel": True,
                    "original_message": "test-value",
                    "source_event_id": 1,
                    "used_static_kb_document_ids": ["test-value"],
                    "user_identifier": "test-value",
                    "id": "test-value",
                    "created_at_unix_ms": 1,
                }
            ],
            "conversation_initiation_source": "unknown",
            "environment": "test-value",
            "type": "llm",
            "success_condition": "test-value",
            "success_examples": [{"response": "test-value", "type": "success"}],
            "failure_examples": [{"response": "test-value", "type": "failure"}],
            "id": "test-value",
            "name": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.tests

    result = service.get(test_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/agent-testing/test-value"
    assert result is not None


def test_update_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
            },
            "from_conversation_metadata": {
                "conversation_id": "test-value",
                "agent_id": "test-value",
                "branch_id": "test-value",
                "workflow_node_id": "test-value",
            },
            "dynamic_variables": {"key": {}},
            "chat_history": [
                {
                    "role": "user",
                    "message": "test-value",
                    "llm_override": "test-value",
                    "producing_llm": "test-value",
                    "time_in_call_secs": 1,
                    "interrupted": True,
                    "ignored_as_backchannel": True,
                    "original_message": "test-value",
                    "source_event_id": 1,
                    "used_static_kb_document_ids": ["test-value"],
                    "user_identifier": "test-value",
                    "id": "test-value",
                    "created_at_unix_ms": 1,
                }
            ],
            "conversation_initiation_source": "unknown",
            "environment": "test-value",
            "type": "llm",
            "success_condition": "test-value",
            "success_examples": [{"response": "test-value", "type": "success"}],
            "failure_examples": [{"response": "test-value", "type": "failure"}],
            "id": "test-value",
            "name": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.tests

    result = service.update(
        test_id="test-value",
        request={
            "from_conversation_metadata": {
                "conversation_id": "test-value",
                "agent_id": "test-value",
                "branch_id": "test-value",
                "workflow_node_id": "test-value",
            },
            "dynamic_variables": {"key": {}},
            "chat_history": [
                {
                    "role": "user",
                    "message": "test-value",
                    "llm_override": "test-value",
                    "producing_llm": "test-value",
                    "time_in_call_secs": 1,
                    "interrupted": True,
                    "ignored_as_backchannel": True,
                    "original_message": "test-value",
                    "source_event_id": 1,
                    "used_static_kb_document_ids": ["test-value"],
                    "user_identifier": "test-value",
                    "id": "test-value",
                    "created_at_unix_ms": 1,
                }
            ],
            "conversation_initiation_source": "unknown",
            "environment": "test-value",
            "type": "llm",
            "success_condition": "test-value",
            "success_examples": [{"response": "test-value", "type": "success"}],
            "failure_examples": [{"response": "test-value", "type": "failure"}],
            "name": "test-value",
            "parent_folder_id": "test-value",
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PUT"
    assert captured.path == "/v1/convai/agent-testing/test-value"
    assert captured.json_body == {
        "from_conversation_metadata": {
            "conversation_id": "test-value",
            "agent_id": "test-value",
            "branch_id": "test-value",
            "workflow_node_id": "test-value",
        },
        "dynamic_variables": {"key": {}},
        "chat_history": [
            {
                "role": "user",
                "message": "test-value",
                "llm_override": "test-value",
                "producing_llm": "test-value",
                "time_in_call_secs": 1,
                "interrupted": True,
                "ignored_as_backchannel": True,
                "original_message": "test-value",
                "source_event_id": 1,
                "used_static_kb_document_ids": ["test-value"],
                "user_identifier": "test-value",
                "id": "test-value",
                "created_at_unix_ms": 1,
            }
        ],
        "conversation_initiation_source": "unknown",
        "environment": "test-value",
        "type": "llm",
        "success_condition": "test-value",
        "success_examples": [{"response": "test-value", "type": "success"}],
        "failure_examples": [{"response": "test-value", "type": "failure"}],
        "name": "test-value",
        "parent_folder_id": "test-value",
    }
    assert result is not None


def test_delete_sends_real_wire_request(transport):
    stub = transport(200, {}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.tests

    result = service.delete(test_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert captured.path == "/v1/convai/agent-testing/test-value"
    assert result is not None


def test_summaries_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "tests": {
                "key": {
                    "id": "test-value",
                    "name": "test-value",
                    "access_info": {
                        "is_creator": True,
                        "creator_name": "test-value",
                        "creator_email": "test-value",
                        "role": "admin",
                    },
                    "created_at_unix_secs": 1,
                    "last_updated_at_unix_secs": 1,
                    "type": "llm",
                    "entity_type": "test",
                    "folder_parent_id": "test-value",
                    "folder_path": [{"id": "test-value", "name": "test-value"}],
                    "children_count": 1,
                    "conversation_initiation_source": "unknown",
                }
            }
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.tests

    result = service.summaries(test_ids=["test-value"])

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/agent-testing/summaries"
    assert captured.json_body == {"test_ids": ["test-value"]}
    assert result is not None


def test_list_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "tests": [
                {
                    "id": "test-value",
                    "name": "test-value",
                    "access_info": {
                        "is_creator": True,
                        "creator_name": "test-value",
                        "creator_email": "test-value",
                        "role": "admin",
                    },
                    "created_at_unix_secs": 1,
                    "last_updated_at_unix_secs": 1,
                    "type": "llm",
                    "entity_type": "test",
                    "folder_parent_id": "test-value",
                    "folder_path": [{"id": "test-value", "name": "test-value"}],
                    "children_count": 1,
                    "conversation_initiation_source": "unknown",
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.tests

    result = service.list(
        cursor="test-value",
        page_size=1,
        search="test-value",
        parent_folder_id="test-value",
        types=["llm"],
        include_folders=True,
        sort_mode="default",
        sharing_mode="all",
        created_by_user_id="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/agent-testing"
    assert captured.query.get("cursor") == ["test-value"]
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("search") == ["test-value"]
    assert captured.query.get("parent_folder_id") == ["test-value"]
    assert captured.query.get("types") == ["llm"]
    assert captured.query.get("include_folders") == ["true"]
    assert captured.query.get("sort_mode") == ["default"]
    assert captured.query.get("sharing_mode") == ["all"]
    assert captured.query.get("created_by_user_id") == ["test-value"]
    assert result is not None
