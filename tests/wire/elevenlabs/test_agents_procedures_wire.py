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
EXPECTED_REQUEST_TESTS = 6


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
            "procedures": [
                {
                    "procedure_id": "test-value",
                    "version_id": "test-value",
                    "name": "test-value",
                    "type": "free_form",
                    "trigger": "test-value",
                    "referenced_tool_ids": ["test-value"],
                    "referenced_kb_ids": ["test-value"],
                    "referenced_procedure_ids": ["test-value"],
                    "referenced_dynamic_variables": ["test-value"],
                    "written_dynamic_variables": ["test-value"],
                    "folder_parent_id": "test-value",
                    "visibility": {
                        "expression": {"type": "string_literal", "value": "test-value"}
                    },
                    "has_draft": True,
                }
            ]
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.procedures

    result = service.list(
        agent_id="test-value", branch_id="test-value", agent_version_id="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert (
        captured.path == "/v1/convai/agents/test-value/branches/test-value/procedures"
    )
    assert captured.query.get("agent_version_id") == ["test-value"]
    assert result is not None


def test_create_sends_real_wire_request(transport):
    stub = transport(200, {"procedure_id": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.procedures

    result = service.create(
        agent_id="test-value",
        branch_id="test-value",
        request={
            "name": "test-value",
            "content": "test-value",
            "type": "free_form",
            "trigger": "test-value",
            "folder_parent_id": "test-value",
            "visibility": {
                "expression": {"value": "test-value", "type": "string_literal"}
            },
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert (
        captured.path == "/v1/convai/agents/test-value/branches/test-value/procedures"
    )
    assert captured.json_body == {
        "name": "test-value",
        "content": "test-value",
        "type": "free_form",
        "trigger": "test-value",
        "folder_parent_id": "test-value",
        "visibility": {"expression": {"value": "test-value", "type": "string_literal"}},
    }
    assert result is not None


def test_compile_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "workflow": {
                "edges": {
                    "key": {
                        "source": "test-value",
                        "target": "test-value",
                        "forward_condition": {
                            "label": "test-value",
                            "type": "unconditional",
                        },
                        "backward_condition": {
                            "label": "test-value",
                            "type": "unconditional",
                        },
                        "reroutes": [{"x": 1, "y": 1}],
                    }
                },
                "nodes": {
                    "key": {
                        "type": "start",
                        "label": "test-value",
                        "position": {"x": 1, "y": 1},
                        "edge_order": ["test-value"],
                    }
                },
                "prevent_subagent_loops": True,
            }
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.procedures

    result = service.compile(agent_id="test-value", branch_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert (
        captured.path
        == "/v1/convai/agents/test-value/branches/test-value/procedures/compile"
    )
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "procedure_id": "test-value",
            "version_id": "test-value",
            "name": "test-value",
            "content": "test-value",
            "type": "free_form",
            "trigger": "test-value",
            "folder_parent_id": "test-value",
            "visibility": {
                "expression": {"type": "string_literal", "value": "test-value"}
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.procedures

    result = service.get(
        agent_id="test-value",
        branch_id="test-value",
        procedure_id="test-value",
        version_id="test-value",
        agent_version_id="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert (
        captured.path
        == "/v1/convai/agents/test-value/branches/test-value/procedures/test-value"
    )
    assert captured.query.get("version_id") == ["test-value"]
    assert captured.query.get("agent_version_id") == ["test-value"]
    assert result is not None


def test_remove_sends_real_wire_request(transport):
    stub = transport(200, {}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.procedures

    result = service.remove(
        agent_id="test-value", branch_id="test-value", procedure_id="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert (
        captured.path
        == "/v1/convai/agents/test-value/branches/test-value/procedures/test-value"
    )
    assert result is not None


def test_update_visibility_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "procedure_id": "test-value",
            "name": "test-value",
            "content": "test-value",
            "type": "free_form",
            "trigger": "test-value",
            "folder_parent_id": "test-value",
            "visibility": {
                "expression": {"type": "string_literal", "value": "test-value"}
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.procedures

    result = service.update_visibility(
        agent_id="test-value",
        branch_id="test-value",
        procedure_id="test-value",
        visibility={"expression": {"value": "test-value", "type": "string_literal"}},
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PATCH"
    assert (
        captured.path
        == "/v1/convai/agents/test-value/branches/test-value/procedures/test-value/visibility"
    )
    assert captured.json_body == {
        "visibility": {"expression": {"value": "test-value", "type": "string_literal"}}
    }
    assert result is not None
