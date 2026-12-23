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


def test_size_sends_real_wire_request(transport):
    stub = transport(200, {"number_of_pages": 1}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base

    result = service.size(agent_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/agent/test-value/knowledge-base/size"
    assert result is not None


def test_list_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "documents": [
                {
                    "id": "test-value",
                    "name": "test-value",
                    "metadata": {
                        "created_at_unix_secs": 1,
                        "last_updated_at_unix_secs": 1,
                        "size_bytes": 1,
                    },
                    "supported_usages": ["prompt"],
                    "access_info": {
                        "is_creator": True,
                        "creator_name": "test-value",
                        "creator_email": "test-value",
                        "role": "admin",
                    },
                    "folder_parent_id": "test-value",
                    "dependent_agents": [
                        {
                            "referenced_resource_ids": ["test-value"],
                            "id": "test-value",
                            "name": "test-value",
                            "created_at_unix_secs": 1,
                            "access_level": "admin",
                            "type": "available",
                        }
                    ],
                    "type": "url",
                    "url": "test-value",
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base

    result = service.list(
        page_size=1,
        search="test-value",
        show_only_owned_documents=True,
        created_by_user_id="test-value",
        types=["file"],
        parent_folder_id="test-value",
        ancestor_folder_id="test-value",
        folders_first=True,
        sort_direction="asc",
        sort_by="name",
        cursor="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/knowledge-base"
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("search") == ["test-value"]
    assert captured.query.get("show_only_owned_documents") == ["true"]
    assert captured.query.get("created_by_user_id") == ["test-value"]
    assert captured.query.get("types") == ["file"]
    assert captured.query.get("parent_folder_id") == ["test-value"]
    assert captured.query.get("ancestor_folder_id") == ["test-value"]
    assert captured.query.get("folders_first") == ["true"]
    assert captured.query.get("sort_direction") == ["asc"]
    assert captured.query.get("sort_by") == ["name"]
    assert captured.query.get("cursor") == ["test-value"]
    assert result is not None


def test_get_or_create_rag_indexes_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "key": {
                "status": "success",
                "data": {
                    "id": "test-value",
                    "model": "e5_mistral_7b_instruct",
                    "status": "new",
                    "progress_percentage": 1,
                    "document_model_index_usage": {"used_bytes": 1},
                },
            }
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base

    result = service.get_or_create_rag_indexes(
        items=[
            {
                "document_id": "test-value",
                "create_if_missing": True,
                "model": "e5_mistral_7b_instruct",
            }
        ]
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/knowledge-base/rag-index"
    assert captured.json_body == {
        "items": [
            {
                "document_id": "test-value",
                "create_if_missing": True,
                "model": "e5_mistral_7b_instruct",
            }
        ]
    }
    assert result is not None


def test_search_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "results": [
                {
                    "document": {
                        "id": "test-value",
                        "name": "test-value",
                        "metadata": {
                            "created_at_unix_secs": 1,
                            "last_updated_at_unix_secs": 1,
                            "size_bytes": 1,
                        },
                        "supported_usages": ["prompt"],
                        "access_info": {
                            "is_creator": True,
                            "creator_name": "test-value",
                            "creator_email": "test-value",
                            "role": "admin",
                        },
                        "folder_parent_id": "test-value",
                        "dependent_agents": [
                            {
                                "referenced_resource_ids": ["test-value"],
                                "id": "test-value",
                                "name": "test-value",
                                "created_at_unix_secs": 1,
                                "access_level": "admin",
                                "type": "available",
                            }
                        ],
                        "type": "url",
                        "url": "test-value",
                    },
                    "search_snippet": [{"value": "test-value", "is_hit": True}],
                    "score": 1,
                }
            ],
            "next_cursor": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base

    result = service.search(
        query="test-value", page_size=1, types=["file"], cursor="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/knowledge-base/search"
    assert captured.query.get("query") == ["test-value"]
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("types") == ["file"]
    assert captured.query.get("cursor") == ["test-value"]
    assert result is not None
