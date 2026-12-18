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


def test_create_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "config": {
                "approval_policy": "auto_approve_all",
                "tool_approval_hashes": [
                    {"tool_name": "test-value", "tool_hash": "test-value"}
                ],
                "transport": "SSE",
                "url": "test-value",
                "secret_token": {"secret_id": "test-value"},
                "request_headers": {"key": "test-value"},
                "request_meta": {"key": "test-value"},
                "auth_connection": {"auth_connection_id": "test-value"},
                "name": "test-value",
                "description": "test-value",
                "force_pre_tool_speech": True,
                "pre_tool_speech": "auto",
                "disable_interruptions": True,
                "interruption_mode": "allow",
                "tool_call_sound": "typing",
                "tool_call_sound_behavior": "auto",
                "execution_mode": "immediate",
                "large_result_handling": {
                    "enabled": True,
                    "max_text_result_length": 262144,
                    "max_voice_result_length": 262144,
                },
                "response_timeout_secs": 5,
                "tool_config_overrides": [
                    {
                        "tool_name": "test-value",
                        "force_pre_tool_speech": True,
                        "disable_interruptions": True,
                        "response_timeout_secs": 5,
                    }
                ],
                "disable_compression": True,
            },
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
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
            "metadata": {"created_at": 1, "owner_user_id": "test-value"},
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.mcp_servers.tool_configs

    result = service.create(
        mcp_server_id="test-value",
        environment="test-value",
        force_pre_tool_speech=True,
        pre_tool_speech="auto",
        disable_interruptions=True,
        interruption_mode="allow",
        tool_call_sound="typing",
        tool_call_sound_behavior="auto",
        execution_mode="immediate",
        large_result_handling={
            "enabled": True,
            "max_text_result_length": 262144,
            "max_voice_result_length": 262144,
        },
        response_timeout_secs=5,
        assignments=[
            {
                "source": "response",
                "dynamic_variable": "test-value",
                "value_path": "test-value",
                "sanitize": True,
                "preserve_native_type": True,
            }
        ],
        input_overrides={"key": {"source": "constant", "constant_value": "test-value"}},
        response_mocks=[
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
        tool_name="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/mcp-servers/test-value/tool-configs"
    assert captured.query.get("environment") == ["test-value"]
    assert captured.json_body == {
        "force_pre_tool_speech": True,
        "pre_tool_speech": "auto",
        "disable_interruptions": True,
        "interruption_mode": "allow",
        "tool_call_sound": "typing",
        "tool_call_sound_behavior": "auto",
        "execution_mode": "immediate",
        "large_result_handling": {
            "enabled": True,
            "max_text_result_length": 262144,
            "max_voice_result_length": 262144,
        },
        "response_timeout_secs": 5,
        "assignments": [
            {
                "source": "response",
                "dynamic_variable": "test-value",
                "value_path": "test-value",
                "sanitize": True,
                "preserve_native_type": True,
            }
        ],
        "input_overrides": {
            "key": {"source": "constant", "constant_value": "test-value"}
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
        "tool_name": "test-value",
    }
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "tool_name": "test-value",
            "force_pre_tool_speech": True,
            "pre_tool_speech": "auto",
            "disable_interruptions": True,
            "interruption_mode": "allow",
            "tool_call_sound": "typing",
            "tool_call_sound_behavior": "auto",
            "execution_mode": "immediate",
            "large_result_handling": {
                "enabled": True,
                "max_text_result_length": 262144,
                "max_voice_result_length": 262144,
            },
            "response_timeout_secs": 5,
            "assignments": [
                {
                    "source": "response",
                    "dynamic_variable": "test-value",
                    "value_path": "test-value",
                    "sanitize": True,
                    "preserve_native_type": True,
                }
            ],
            "input_overrides": {
                "key": {"constant_value": "test-value", "source": "constant"}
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
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.mcp_servers.tool_configs

    result = service.get(mcp_server_id="test-value", tool_name="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/mcp-servers/test-value/tool-configs/test-value"
    assert result is not None


def test_update_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "config": {
                "approval_policy": "auto_approve_all",
                "tool_approval_hashes": [
                    {"tool_name": "test-value", "tool_hash": "test-value"}
                ],
                "transport": "SSE",
                "url": "test-value",
                "secret_token": {"secret_id": "test-value"},
                "request_headers": {"key": "test-value"},
                "request_meta": {"key": "test-value"},
                "auth_connection": {"auth_connection_id": "test-value"},
                "name": "test-value",
                "description": "test-value",
                "force_pre_tool_speech": True,
                "pre_tool_speech": "auto",
                "disable_interruptions": True,
                "interruption_mode": "allow",
                "tool_call_sound": "typing",
                "tool_call_sound_behavior": "auto",
                "execution_mode": "immediate",
                "large_result_handling": {
                    "enabled": True,
                    "max_text_result_length": 262144,
                    "max_voice_result_length": 262144,
                },
                "response_timeout_secs": 5,
                "tool_config_overrides": [
                    {
                        "tool_name": "test-value",
                        "force_pre_tool_speech": True,
                        "disable_interruptions": True,
                        "response_timeout_secs": 5,
                    }
                ],
                "disable_compression": True,
            },
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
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
            "metadata": {"created_at": 1, "owner_user_id": "test-value"},
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.mcp_servers.tool_configs

    result = service.update(
        mcp_server_id="test-value",
        tool_name="test-value",
        environment="test-value",
        force_pre_tool_speech=True,
        pre_tool_speech="auto",
        disable_interruptions=True,
        interruption_mode="allow",
        tool_call_sound="typing",
        tool_call_sound_behavior="auto",
        execution_mode="immediate",
        large_result_handling={
            "enabled": True,
            "max_text_result_length": 262144,
            "max_voice_result_length": 262144,
        },
        response_timeout_secs=5,
        assignments=[
            {
                "source": "response",
                "dynamic_variable": "test-value",
                "value_path": "test-value",
                "sanitize": True,
                "preserve_native_type": True,
            }
        ],
        input_overrides={"key": {"source": "constant", "constant_value": "test-value"}},
        response_mocks=[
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
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PATCH"
    assert captured.path == "/v1/convai/mcp-servers/test-value/tool-configs/test-value"
    assert captured.query.get("environment") == ["test-value"]
    assert captured.json_body == {
        "force_pre_tool_speech": True,
        "pre_tool_speech": "auto",
        "disable_interruptions": True,
        "interruption_mode": "allow",
        "tool_call_sound": "typing",
        "tool_call_sound_behavior": "auto",
        "execution_mode": "immediate",
        "large_result_handling": {
            "enabled": True,
            "max_text_result_length": 262144,
            "max_voice_result_length": 262144,
        },
        "response_timeout_secs": 5,
        "assignments": [
            {
                "source": "response",
                "dynamic_variable": "test-value",
                "value_path": "test-value",
                "sanitize": True,
                "preserve_native_type": True,
            }
        ],
        "input_overrides": {
            "key": {"source": "constant", "constant_value": "test-value"}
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
    stub = transport(
        200,
        {
            "id": "test-value",
            "config": {
                "approval_policy": "auto_approve_all",
                "tool_approval_hashes": [
                    {"tool_name": "test-value", "tool_hash": "test-value"}
                ],
                "transport": "SSE",
                "url": "test-value",
                "secret_token": {"secret_id": "test-value"},
                "request_headers": {"key": "test-value"},
                "request_meta": {"key": "test-value"},
                "auth_connection": {"auth_connection_id": "test-value"},
                "name": "test-value",
                "description": "test-value",
                "force_pre_tool_speech": True,
                "pre_tool_speech": "auto",
                "disable_interruptions": True,
                "interruption_mode": "allow",
                "tool_call_sound": "typing",
                "tool_call_sound_behavior": "auto",
                "execution_mode": "immediate",
                "large_result_handling": {
                    "enabled": True,
                    "max_text_result_length": 262144,
                    "max_voice_result_length": 262144,
                },
                "response_timeout_secs": 5,
                "tool_config_overrides": [
                    {
                        "tool_name": "test-value",
                        "force_pre_tool_speech": True,
                        "disable_interruptions": True,
                        "response_timeout_secs": 5,
                    }
                ],
                "disable_compression": True,
            },
            "access_info": {
                "is_creator": True,
                "creator_name": "test-value",
                "creator_email": "test-value",
                "role": "admin",
                "anonymous_access_level_override": "admin",
                "access_source": "creator",
            },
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
            "metadata": {"created_at": 1, "owner_user_id": "test-value"},
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.mcp_servers.tool_configs

    result = service.delete(mcp_server_id="test-value", tool_name="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert captured.path == "/v1/convai/mcp-servers/test-value/tool-configs/test-value"
    assert result is not None
