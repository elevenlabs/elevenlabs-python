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
EXPECTED_REQUEST_TESTS = 14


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


def test_create_from_url_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "name": "test-value",
            "folder_path": [{"id": "test-value"}],
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base.documents

    result = service.create_from_url(
        url="test-value",
        name="test-value",
        parent_folder_id="test-value",
        enable_auto_sync=True,
        auto_remove=True,
        minimum_frequency_days=1,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/knowledge-base/url"
    assert captured.json_body == {
        "url": "test-value",
        "name": "test-value",
        "parent_folder_id": "test-value",
        "enable_auto_sync": True,
        "auto_remove": True,
        "minimum_frequency_days": 1,
    }
    assert result is not None


def test_create_from_text_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "name": "test-value",
            "folder_path": [{"id": "test-value"}],
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base.documents

    result = service.create_from_text(
        text="test-value", name="test-value", parent_folder_id="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/knowledge-base/text"
    assert captured.json_body == {
        "text": "test-value",
        "name": "test-value",
        "parent_folder_id": "test-value",
    }
    assert result is not None


def test_create_folder_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "name": "test-value",
            "folder_path": [{"id": "test-value"}],
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base.documents

    result = service.create_folder(
        name="test-value",
        parent_folder_id="test-value",
        enable_auto_sync=True,
        auto_remove=True,
        minimum_frequency_days=1,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/knowledge-base/folder"
    assert captured.json_body == {
        "name": "test-value",
        "parent_folder_id": "test-value",
        "enable_auto_sync": True,
        "auto_remove": True,
        "minimum_frequency_days": 1,
    }
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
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
            "chunking_override": {
                "max_chunk_size": 1,
                "overlap_percentage": 1,
                "custom_separators": ["test-value"],
            },
            "folder_path": [{"id": "test-value", "name": "test-value"}],
            "type": "url",
            "url": "test-value",
            "extracted_inner_html": "test-value",
            "content_format": "html",
            "auto_sync_info": {
                "minimum_frequency_days": 1,
                "auto_remove": True,
                "consec_failures": 0,
                "next_refresh_by": 1,
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base.documents

    result = service.get(documentation_id="test-value", agent_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/knowledge-base/test-value"
    assert captured.query.get("agent_id") == ["test-value"]
    assert result is not None


def test_update_sends_real_wire_request(transport):
    stub = transport(
        200,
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
            "chunking_override": {
                "max_chunk_size": 1,
                "overlap_percentage": 1,
                "custom_separators": ["test-value"],
            },
            "folder_path": [{"id": "test-value", "name": "test-value"}],
            "type": "url",
            "url": "test-value",
            "extracted_inner_html": "test-value",
            "content_format": "html",
            "auto_sync_info": {
                "minimum_frequency_days": 1,
                "auto_remove": True,
                "consec_failures": 0,
                "next_refresh_by": 1,
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base.documents

    result = service.update(
        documentation_id="test-value",
        name="test-value",
        content="test-value",
        enable_auto_sync=True,
        auto_remove=True,
        minimum_frequency_days=1,
        tighten_only=True,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PATCH"
    assert captured.path == "/v1/convai/knowledge-base/test-value"
    assert captured.json_body == {
        "name": "test-value",
        "content": "test-value",
        "enable_auto_sync": True,
        "auto_remove": True,
        "minimum_frequency_days": 1,
        "tighten_only": True,
    }
    assert result is not None


def test_delete_sends_real_wire_request(transport):
    stub = transport(200, {}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base.documents

    result = service.delete(documentation_id="test-value", force=True)

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert captured.path == "/v1/convai/knowledge-base/test-value"
    assert captured.query.get("force") == ["true"]
    assert result is not None


def test_get_chunking_override_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "chunking_override": {
                "max_chunk_size": 1,
                "overlap_percentage": 1,
                "custom_separators": ["test-value"],
            },
            "effective_chunking_override": {
                "max_chunk_size": 1,
                "overlap_percentage": 1,
                "custom_separators": ["test-value"],
            },
            "inherited_chunking_override": {
                "max_chunk_size": 1,
                "overlap_percentage": 1,
                "custom_separators": ["test-value"],
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base.documents

    result = service.get_chunking_override(documentation_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/knowledge-base/test-value/chunking-override"
    assert result is not None


def test_update_chunking_override_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "chunking_override": {
                "max_chunk_size": 1,
                "overlap_percentage": 1,
                "custom_separators": ["test-value"],
            },
            "reindex_queued": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base.documents

    result = service.update_chunking_override(
        documentation_id="test-value",
        chunking_override={
            "max_chunk_size": 200,
            "overlap_percentage": 0,
            "custom_separators": ["test-value"],
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PATCH"
    assert captured.path == "/v1/convai/knowledge-base/test-value/chunking-override"
    assert captured.json_body == {
        "chunking_override": {
            "max_chunk_size": 200,
            "overlap_percentage": 0,
            "custom_separators": ["test-value"],
        }
    }
    assert result is not None


def test_get_agents_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "agents": [
                {
                    "referenced_resource_ids": ["test-value"],
                    "id": "test-value",
                    "name": "test-value",
                    "created_at_unix_secs": 1,
                    "access_level": "admin",
                    "type": "available",
                }
            ],
            "branches": [
                {
                    "agent_id": "test-value",
                    "agent_name": "test-value",
                    "branch_id": "test-value",
                    "branch_name": "test-value",
                    "is_main": True,
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base.documents

    result = service.get_agents(
        documentation_id="test-value",
        dependent_type="direct",
        page_size=1,
        cursor="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/knowledge-base/test-value/dependent-agents"
    assert captured.query.get("dependent_type") == ["direct"]
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("cursor") == ["test-value"]
    assert result is not None


def test_get_bulk_agents_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "agents": [
                {
                    "referenced_resource_ids": ["test-value"],
                    "id": "test-value",
                    "name": "test-value",
                    "created_at_unix_secs": 1,
                    "access_level": "admin",
                    "type": "available",
                }
            ],
            "branches": [
                {
                    "agent_id": "test-value",
                    "agent_name": "test-value",
                    "branch_id": "test-value",
                    "branch_name": "test-value",
                    "is_main": True,
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base.documents

    result = service.get_bulk_agents(
        dependent_type="direct",
        page_size=1,
        cursor="test-value",
        document_ids=["test-value"],
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/knowledge-base/dependent-agents"
    assert captured.query.get("dependent_type") == ["direct"]
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("cursor") == ["test-value"]
    assert captured.json_body == {"document_ids": ["test-value"]}
    assert result is not None


def test_get_source_file_url_sends_real_wire_request(transport):
    stub = transport(200, {"signed_url": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base.documents

    result = service.get_source_file_url(documentation_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/knowledge-base/test-value/source-file-url"
    assert result is not None


def test_move_sends_real_wire_request(transport):
    stub = transport(200, None, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base.documents

    service.move(document_id="test-value", move_to="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/knowledge-base/test-value/move"
    assert captured.json_body == {"move_to": "test-value"}


def test_bulk_move_sends_real_wire_request(transport):
    stub = transport(200, None, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base.documents

    service.bulk_move(document_ids=["test-value"], move_to="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/knowledge-base/bulk-move"
    assert captured.json_body == {
        "document_ids": ["test-value"],
        "move_to": "test-value",
    }


def test_bulk_delete_sends_real_wire_request(transport):
    stub = transport(
        200,
        {"key": {"status": "success", "data": {"id": "test-value"}}},
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base.documents

    result = service.bulk_delete(document_ids=["test-value"], force=True)

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/knowledge-base/bulk-delete"
    assert captured.json_body == {"document_ids": ["test-value"], "force": True}
    assert result is not None
