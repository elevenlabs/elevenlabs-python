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
        [
            {
                "phone_number": "test-value",
                "label": "test-value",
                "supports_inbound": True,
                "supports_outbound": True,
                "phone_number_id": "test-value",
                "assigned_agent": {
                    "agent_id": "test-value",
                    "agent_name": "test-value",
                    "environment": "test-value",
                    "branch_id": "test-value",
                },
                "provider": "twilio",
            }
        ],
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.phone_numbers

    result = service.list(
        provider="twilio", agent_id="test-value", branch_id="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/phone-numbers"
    assert captured.query.get("provider") == ["twilio"]
    assert captured.query.get("agent_id") == ["test-value"]
    assert captured.query.get("branch_id") == ["test-value"]
    assert result is not None


def test_create_sends_real_wire_request(transport):
    stub = transport(200, {"phone_number_id": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.phone_numbers

    result = service.create(
        request={
            "phone_number": "test-value",
            "label": "test-value",
            "supports_inbound": True,
            "supports_outbound": True,
            "provider": "twilio",
            "agent_id": "test-value",
            "sid": "test-value",
            "token": "test-value",
            "account_auth_token": "test-value",
            "region_config": {
                "region_id": "us1",
                "token": "test-value",
                "edge_location": "ashburn",
            },
            "enable_sms": True,
        }
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/phone-numbers"
    assert captured.json_body == {
        "phone_number": "test-value",
        "label": "test-value",
        "supports_inbound": True,
        "supports_outbound": True,
        "provider": "twilio",
        "agent_id": "test-value",
        "sid": "test-value",
        "token": "test-value",
        "account_auth_token": "test-value",
        "region_config": {
            "region_id": "us1",
            "token": "test-value",
            "edge_location": "ashburn",
        },
        "enable_sms": True,
    }
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "phone_number": "test-value",
            "label": "test-value",
            "supports_inbound": True,
            "supports_outbound": True,
            "phone_number_id": "test-value",
            "assigned_agent": {
                "agent_id": "test-value",
                "agent_name": "test-value",
                "environment": "test-value",
                "branch_id": "test-value",
            },
            "provider": "twilio",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.phone_numbers

    result = service.get(phone_number_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/phone-numbers/test-value"
    assert result is not None


def test_update_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "phone_number": "test-value",
            "label": "test-value",
            "supports_inbound": True,
            "supports_outbound": True,
            "phone_number_id": "test-value",
            "assigned_agent": {
                "agent_id": "test-value",
                "agent_name": "test-value",
                "environment": "test-value",
                "branch_id": "test-value",
            },
            "provider": "twilio",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.phone_numbers

    result = service.update(
        phone_number_id="test-value",
        agent_id="test-value",
        label="test-value",
        inbound_trunk_config={
            "allowed_addresses": ["test-value"],
            "allowed_numbers": ["test-value"],
            "media_encryption": "disabled",
            "credentials": {"username": "test-value", "password": "test-value"},
            "remote_domains": ["test-value"],
            "attributes_to_headers": {"key": "test-value"},
            "wait_for_ack": True,
        },
        outbound_trunk_config={
            "address": "test-value",
            "transport": "auto",
            "media_encryption": "disabled",
            "headers": {"key": "test-value"},
            "attributes_to_headers": {"key": "test-value"},
            "credentials": {"username": "test-value", "password": "test-value"},
            "enabled_codecs": ["G722/8000"],
        },
        livekit_stack="standard",
        store_sip_messages=True,
        environment="test-value",
        branch_id="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PATCH"
    assert captured.path == "/v1/convai/phone-numbers/test-value"
    assert captured.json_body == {
        "agent_id": "test-value",
        "label": "test-value",
        "inbound_trunk_config": {
            "allowed_addresses": ["test-value"],
            "allowed_numbers": ["test-value"],
            "media_encryption": "disabled",
            "credentials": {"username": "test-value", "password": "test-value"},
            "remote_domains": ["test-value"],
            "attributes_to_headers": {"key": "test-value"},
            "wait_for_ack": True,
        },
        "outbound_trunk_config": {
            "address": "test-value",
            "transport": "auto",
            "media_encryption": "disabled",
            "headers": {"key": "test-value"},
            "attributes_to_headers": {"key": "test-value"},
            "credentials": {"username": "test-value", "password": "test-value"},
            "enabled_codecs": ["G722/8000"],
        },
        "livekit_stack": "standard",
        "store_sip_messages": True,
        "environment": "test-value",
        "branch_id": "test-value",
    }
    assert result is not None


def test_delete_sends_real_wire_request(transport):
    stub = transport(200, {}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.phone_numbers

    result = service.delete(phone_number_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert captured.path == "/v1/convai/phone-numbers/test-value"
    assert result is not None


def test_list_v_2_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "phone_numbers": [
                {
                    "phone_number": "test-value",
                    "label": "test-value",
                    "supports_inbound": True,
                    "supports_outbound": True,
                    "phone_number_id": "test-value",
                    "provider": "twilio",
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.phone_numbers

    result = service.list_v_2(
        page_size=1,
        search="test-value",
        label="test-value",
        phone_number="test-value",
        provider="twilio",
        supports_outbound=True,
        agent_id="test-value",
        branch_id="test-value",
        sort_by="label",
        sort_direction="asc",
        cursor="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/v2/phone-numbers"
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("search") == ["test-value"]
    assert captured.query.get("label") == ["test-value"]
    assert captured.query.get("phone_number") == ["test-value"]
    assert captured.query.get("provider") == ["twilio"]
    assert captured.query.get("supports_outbound") == ["true"]
    assert captured.query.get("agent_id") == ["test-value"]
    assert captured.query.get("branch_id") == ["test-value"]
    assert captured.query.get("sort_by") == ["label"]
    assert captured.query.get("sort_direction") == ["asc"]
    assert captured.query.get("cursor") == ["test-value"]
    assert result is not None


def test_get_sip_messages_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "sip_messages": [
                {
                    "call_id": "test-value",
                    "phone_numbers": ["test-value"],
                    "local_address": "test-value",
                    "remote_address": "test-value",
                    "transport": "test-value",
                    "raw_message": "test-value",
                    "error_message": "test-value",
                    "direction": "in",
                    "created_at_unix_micro": 1,
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.phone_numbers

    result = service.get_sip_messages(
        phone_number_id="test-value", page_size=1, cursor="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/phone-numbers/test-value/sip-messages"
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("cursor") == ["test-value"]
    assert result is not None
