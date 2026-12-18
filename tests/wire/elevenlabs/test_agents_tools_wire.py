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
            "tools": [
                {
                    "id": "test-value",
                    "tool_config": {
                        "name": "test-value",
                        "description": "test-value",
                        "response_timeout_secs": 5,
                        "disable_interruptions": True,
                        "force_pre_tool_speech": True,
                        "api_schema": {
                            "url": "test-value",
                            "auth_resolved_params": ["test-value"],
                        },
                        "follow_redirects": True,
                        "follow_redirects_allowed_domains": ["test-value"],
                        "type": "webhook",
                    },
                    "access_info": {
                        "is_creator": True,
                        "creator_name": "test-value",
                        "creator_email": "test-value",
                        "role": "admin",
                    },
                    "usage_stats": {"total_calls": 1, "avg_latency_secs": 1},
                    "response_mocks": [{"mock_result": "test-value", "is_error": True}],
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.tools

    result = service.list(
        search="test-value",
        page_size=1,
        show_only_owned_documents=True,
        created_by_user_id="test-value",
        types=["webhook"],
        sort_direction="asc",
        sort_by="name",
        used_by_agent_id="test-value",
        cursor="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/tools"
    assert captured.query.get("search") == ["test-value"]
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("show_only_owned_documents") == ["true"]
    assert captured.query.get("created_by_user_id") == ["test-value"]
    assert captured.query.get("types") == ["webhook"]
    assert captured.query.get("sort_direction") == ["asc"]
    assert captured.query.get("sort_by") == ["name"]
    assert captured.query.get("used_by_agent_id") == ["test-value"]
    assert captured.query.get("cursor") == ["test-value"]
    assert result is not None


def test_create_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "tool_config": {
                "name": "test-value",
                "description": "test-value",
                "response_timeout_secs": 5,
                "disable_interruptions": True,
                "force_pre_tool_speech": True,
                "api_schema": {
                    "url": "test-value",
                    "auth_resolved_params": ["test-value"],
                },
                "follow_redirects": True,
                "follow_redirects_allowed_domains": ["test-value"],
                "type": "webhook",
            },
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
            "usage_stats": {"total_calls": 1, "avg_latency_secs": 1},
            "response_mocks": [
                {
                    "parameter_conditions": [
                        {
                            "eval": {"type": "llm", "description": "test-value"},
                            "path": "test-value",
                        }
                    ],
                    "mock_result": "test-value",
                    "is_error": True,
                }
            ],
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.tools

    result = service.create(
        request={
            "tool_config": {
                "name": "test-value",
                "description": "test-value",
                "response_timeout_secs": 5,
                "disable_interruptions": True,
                "force_pre_tool_speech": True,
                "api_schema": {
                    "url": "test-value",
                    "auth_resolved_params": ["test-value"],
                },
                "follow_redirects": True,
                "follow_redirects_allowed_domains": ["test-value"],
                "type": "webhook",
            },
            "response_mocks": [
                {
                    "parameter_conditions": [
                        {
                            "eval": {"type": "llm", "description": "test-value"},
                            "path": "test-value",
                        }
                    ],
                    "mock_result": "test-value",
                    "is_error": True,
                }
            ],
        }
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/tools"
    assert captured.json_body == {
        "tool_config": {
            "name": "test-value",
            "description": "test-value",
            "response_timeout_secs": 5,
            "disable_interruptions": True,
            "force_pre_tool_speech": True,
            "api_schema": {"url": "test-value", "auth_resolved_params": ["test-value"]},
            "follow_redirects": True,
            "follow_redirects_allowed_domains": ["test-value"],
            "type": "webhook",
        },
        "response_mocks": [
            {
                "parameter_conditions": [
                    {
                        "eval": {"type": "llm", "description": "test-value"},
                        "path": "test-value",
                    }
                ],
                "mock_result": "test-value",
                "is_error": True,
            }
        ],
    }
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "tool_config": {
                "name": "test-value",
                "description": "test-value",
                "response_timeout_secs": 5,
                "disable_interruptions": True,
                "force_pre_tool_speech": True,
                "api_schema": {
                    "url": "test-value",
                    "auth_resolved_params": ["test-value"],
                },
                "follow_redirects": True,
                "follow_redirects_allowed_domains": ["test-value"],
                "type": "webhook",
            },
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
            "usage_stats": {"total_calls": 1, "avg_latency_secs": 1},
            "response_mocks": [
                {
                    "parameter_conditions": [
                        {
                            "eval": {"type": "llm", "description": "test-value"},
                            "path": "test-value",
                        }
                    ],
                    "mock_result": "test-value",
                    "is_error": True,
                }
            ],
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.tools

    result = service.get(tool_id="test-value", environment="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/tools/test-value"
    assert captured.query.get("environment") == ["test-value"]
    assert result is not None


def test_update_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "tool_config": {
                "name": "test-value",
                "description": "test-value",
                "response_timeout_secs": 5,
                "disable_interruptions": True,
                "force_pre_tool_speech": True,
                "api_schema": {
                    "url": "test-value",
                    "auth_resolved_params": ["test-value"],
                },
                "follow_redirects": True,
                "follow_redirects_allowed_domains": ["test-value"],
                "type": "webhook",
            },
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
            "usage_stats": {"total_calls": 1, "avg_latency_secs": 1},
            "response_mocks": [
                {
                    "parameter_conditions": [
                        {
                            "eval": {"type": "llm", "description": "test-value"},
                            "path": "test-value",
                        }
                    ],
                    "mock_result": "test-value",
                    "is_error": True,
                }
            ],
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.tools

    result = service.update(
        tool_id="test-value",
        request={
            "tool_config": {
                "name": "test-value",
                "description": "test-value",
                "response_timeout_secs": 5,
                "disable_interruptions": True,
                "force_pre_tool_speech": True,
                "api_schema": {
                    "url": "test-value",
                    "auth_resolved_params": ["test-value"],
                },
                "follow_redirects": True,
                "follow_redirects_allowed_domains": ["test-value"],
                "type": "webhook",
            },
            "response_mocks": [
                {
                    "parameter_conditions": [
                        {
                            "eval": {"type": "llm", "description": "test-value"},
                            "path": "test-value",
                        }
                    ],
                    "mock_result": "test-value",
                    "is_error": True,
                }
            ],
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PATCH"
    assert captured.path == "/v1/convai/tools/test-value"
    assert captured.json_body == {
        "tool_config": {
            "name": "test-value",
            "description": "test-value",
            "response_timeout_secs": 5,
            "disable_interruptions": True,
            "force_pre_tool_speech": True,
            "api_schema": {"url": "test-value", "auth_resolved_params": ["test-value"]},
            "follow_redirects": True,
            "follow_redirects_allowed_domains": ["test-value"],
            "type": "webhook",
        },
        "response_mocks": [
            {
                "parameter_conditions": [
                    {
                        "eval": {"type": "llm", "description": "test-value"},
                        "path": "test-value",
                    }
                ],
                "mock_result": "test-value",
                "is_error": True,
            }
        ],
    }
    assert result is not None


def test_delete_sends_real_wire_request(transport):
    stub = transport(200, {}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.tools

    result = service.delete(tool_id="test-value", force=True)

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert captured.path == "/v1/convai/tools/test-value"
    assert captured.query.get("force") == ["true"]
    assert result is not None


def test_get_dependent_agents_sends_real_wire_request(transport):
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
    service = BaseElevenLabs(base_url=BASE_URL).agents.tools

    result = service.get_dependent_agents(
        tool_id="test-value", cursor="test-value", page_size=1, include_branches=True
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/tools/test-value/dependent-agents"
    assert captured.query.get("cursor") == ["test-value"]
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("include_branches") == ["true"]
    assert result is not None
