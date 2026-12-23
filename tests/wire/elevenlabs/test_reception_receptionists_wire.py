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
EXPECTED_REQUEST_TESTS = 3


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
                "agent_id": "test-value",
                "config": {
                    "additional_instructions": "test-value",
                    "tone_traits": ["test-value"],
                    "details_to_collect": ["test-value"],
                    "llm": "gpt-4o-mini",
                    "reasoning_effort": "none",
                    "disable_rag": True,
                    "background_voice_detection": True,
                    "turn_eagerness": "patient",
                    "voice_id": "test-value",
                    "language": "test-value",
                    "additional_languages": ["test-value"],
                    "first_message": "test-value",
                    "first_message_mode": "interruptible",
                    "enable_end_call_tool": True,
                    "enable_skip_turn_tool": True,
                    "enable_play_keypad_touch_tone_tool": True,
                    "agent_rules": [
                        {
                            "title": "test-value",
                            "description": "test-value",
                            "id": "test-value",
                            "created_at_unix": 1,
                            "updated_at_unix": 1,
                        }
                    ],
                    "transfer_rules": [
                        {
                            "label": "test-value",
                            "phone_number": "test-value",
                            "condition": "test-value",
                            "post_dial_digits": "test-value",
                            "id": "test-value",
                            "created_at_unix": 1,
                            "updated_at_unix": 1,
                        }
                    ],
                    "hide_caller_number_on_transfers": True,
                    "record_after_transfers": True,
                    "procedures": [
                        {
                            "name": "test-value",
                            "trigger": "test-value",
                            "body": "test-value",
                            "id": "test-value",
                            "created_at_unix": 1,
                            "updated_at_unix": 1,
                            "source_key": "test-value",
                        }
                    ],
                    "enable_secure_mode": True,
                    "enable_spam_protection": True,
                },
                "deactivated_at_unix": 1,
                "deactivation_reason": "tier_downgrade",
                "name": "test-value",
                "agent_exists": True,
                "is_transfer_allowed": True,
                "widget": {
                    "orb_color_1": "test-value",
                    "orb_color_2": "test-value",
                    "variant": "tiny",
                    "placement": "top-left",
                    "dismissible": True,
                    "main_label": "test-value",
                    "start_call": "test-value",
                },
                "is_active": True,
            }
        ],
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).reception.receptionists

    result = service.list(xi_workspace_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/reception/customer-facing-agents"
    assert captured.headers.get("xi-workspace-id") == "test-value"
    assert result is not None


def test_update_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "agent_id": "test-value",
            "config": {
                "additional_instructions": "test-value",
                "tone_traits": ["test-value"],
                "details_to_collect": ["test-value"],
                "llm": "gpt-4o-mini",
                "reasoning_effort": "none",
                "disable_rag": True,
                "background_voice_detection": True,
                "turn_eagerness": "patient",
                "voice_id": "test-value",
                "language": "test-value",
                "additional_languages": ["test-value"],
                "first_message": "test-value",
                "first_message_mode": "interruptible",
                "enable_end_call_tool": True,
                "enable_skip_turn_tool": True,
                "enable_play_keypad_touch_tone_tool": True,
                "agent_rules": [
                    {
                        "title": "test-value",
                        "description": "test-value",
                        "id": "test-value",
                        "created_at_unix": 1,
                        "updated_at_unix": 1,
                    }
                ],
                "transfer_rules": [
                    {
                        "label": "test-value",
                        "phone_number": "test-value",
                        "condition": "test-value",
                        "post_dial_digits": "test-value",
                        "id": "test-value",
                        "created_at_unix": 1,
                        "updated_at_unix": 1,
                    }
                ],
                "hide_caller_number_on_transfers": True,
                "record_after_transfers": True,
                "procedures": [
                    {
                        "name": "test-value",
                        "trigger": "test-value",
                        "body": "test-value",
                        "id": "test-value",
                        "created_at_unix": 1,
                        "updated_at_unix": 1,
                        "source_key": "test-value",
                    }
                ],
                "enable_secure_mode": True,
                "enable_spam_protection": True,
            },
            "deactivated_at_unix": 1,
            "deactivation_reason": "tier_downgrade",
            "name": "test-value",
            "agent_exists": True,
            "is_transfer_allowed": True,
            "widget": {
                "orb_color_1": "test-value",
                "orb_color_2": "test-value",
                "variant": "tiny",
                "placement": "top-left",
                "dismissible": True,
                "main_label": "test-value",
                "start_call": "test-value",
            },
            "is_active": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).reception.receptionists

    result = service.update(
        agent_id="test-value",
        xi_workspace_id="test-value",
        config={
            "additional_instructions": "test-value",
            "tone_traits": ["test-value"],
            "details_to_collect": ["test-value"],
            "llm": "gpt-4o-mini",
            "reasoning_effort": "none",
            "disable_rag": True,
            "background_voice_detection": True,
            "turn_eagerness": "patient",
            "voice_id": "test-value",
            "language": "test-value",
            "additional_languages": ["test-value"],
            "first_message": "test-value",
            "first_message_mode": "interruptible",
            "enable_end_call_tool": True,
            "enable_skip_turn_tool": True,
            "enable_play_keypad_touch_tone_tool": True,
            "hide_caller_number_on_transfers": True,
            "record_after_transfers": True,
            "enable_secure_mode": True,
            "enable_spam_protection": True,
        },
        name="test-value",
        widget={
            "orb_color_1": "test-value",
            "orb_color_2": "test-value",
            "variant": "tiny",
            "placement": "top-left",
            "dismissible": True,
            "main_label": "test-value",
            "start_call": "test-value",
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PATCH"
    assert captured.path == "/v1/reception/customer-facing-agents/test-value"
    assert captured.headers.get("xi-workspace-id") == "test-value"
    assert captured.json_body == {
        "config": {
            "additional_instructions": "test-value",
            "tone_traits": ["test-value"],
            "details_to_collect": ["test-value"],
            "llm": "gpt-4o-mini",
            "reasoning_effort": "none",
            "disable_rag": True,
            "background_voice_detection": True,
            "turn_eagerness": "patient",
            "voice_id": "test-value",
            "language": "test-value",
            "additional_languages": ["test-value"],
            "first_message": "test-value",
            "first_message_mode": "interruptible",
            "enable_end_call_tool": True,
            "enable_skip_turn_tool": True,
            "enable_play_keypad_touch_tone_tool": True,
            "hide_caller_number_on_transfers": True,
            "record_after_transfers": True,
            "enable_secure_mode": True,
            "enable_spam_protection": True,
        },
        "name": "test-value",
        "widget": {
            "orb_color_1": "test-value",
            "orb_color_2": "test-value",
            "variant": "tiny",
            "placement": "top-left",
            "dismissible": True,
            "main_label": "test-value",
            "start_call": "test-value",
        },
    }
    assert result is not None


def test_activate_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "agent_id": "test-value",
            "config": {
                "additional_instructions": "test-value",
                "tone_traits": ["test-value"],
                "details_to_collect": ["test-value"],
                "llm": "gpt-4o-mini",
                "reasoning_effort": "none",
                "disable_rag": True,
                "background_voice_detection": True,
                "turn_eagerness": "patient",
                "voice_id": "test-value",
                "language": "test-value",
                "additional_languages": ["test-value"],
                "first_message": "test-value",
                "first_message_mode": "interruptible",
                "enable_end_call_tool": True,
                "enable_skip_turn_tool": True,
                "enable_play_keypad_touch_tone_tool": True,
                "agent_rules": [
                    {
                        "title": "test-value",
                        "description": "test-value",
                        "id": "test-value",
                        "created_at_unix": 1,
                        "updated_at_unix": 1,
                    }
                ],
                "transfer_rules": [
                    {
                        "label": "test-value",
                        "phone_number": "test-value",
                        "condition": "test-value",
                        "post_dial_digits": "test-value",
                        "id": "test-value",
                        "created_at_unix": 1,
                        "updated_at_unix": 1,
                    }
                ],
                "hide_caller_number_on_transfers": True,
                "record_after_transfers": True,
                "procedures": [
                    {
                        "name": "test-value",
                        "trigger": "test-value",
                        "body": "test-value",
                        "id": "test-value",
                        "created_at_unix": 1,
                        "updated_at_unix": 1,
                        "source_key": "test-value",
                    }
                ],
                "enable_secure_mode": True,
                "enable_spam_protection": True,
            },
            "deactivated_at_unix": 1,
            "deactivation_reason": "tier_downgrade",
            "name": "test-value",
            "agent_exists": True,
            "is_transfer_allowed": True,
            "widget": {
                "orb_color_1": "test-value",
                "orb_color_2": "test-value",
                "variant": "tiny",
                "placement": "top-left",
                "dismissible": True,
                "main_label": "test-value",
                "start_call": "test-value",
            },
            "is_active": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).reception.receptionists

    result = service.activate(agent_id="test-value", xi_workspace_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/reception/customer-facing-agents/test-value/activate"
    assert captured.headers.get("xi-workspace-id") == "test-value"
    assert result is not None
