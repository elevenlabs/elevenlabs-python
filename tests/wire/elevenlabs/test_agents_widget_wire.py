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
EXPECTED_REQUEST_TESTS = 1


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


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "agent_id": "test-value",
            "widget_config": {
                "variant": "tiny",
                "placement": "top-left",
                "expandable": "never",
                "avatar": {
                    "color_1": "test-value",
                    "color_2": "test-value",
                    "type": "orb",
                },
                "feedback_mode": "none",
                "end_feedback": {},
                "bg_color": "test-value",
                "text_color": "test-value",
                "btn_color": "test-value",
                "btn_text_color": "test-value",
                "border_color": "test-value",
                "focus_color": "test-value",
                "border_radius": 1,
                "btn_radius": 1,
                "action_text": "test-value",
                "start_call_text": "test-value",
                "end_call_text": "test-value",
                "expand_text": "test-value",
                "listening_text": "test-value",
                "speaking_text": "test-value",
                "shareable_page_text": "test-value",
                "shareable_page_show_terms": True,
                "terms_text": "test-value",
                "terms_html": "test-value",
                "terms_key": "test-value",
                "show_avatar_when_collapsed": True,
                "disable_banner": True,
                "override_link": "test-value",
                "markdown_link_allowed_hosts": [{"hostname": "test-value"}],
                "markdown_link_include_www": True,
                "markdown_link_allow_http": True,
                "mic_muting_enabled": True,
                "transcript_enabled": True,
                "text_input_enabled": True,
                "conversation_mode_toggle_enabled": True,
                "default_expanded": True,
                "always_expanded": True,
                "dismissible": True,
                "start_collapsed": "never",
                "show_agent_status": True,
                "show_conversation_id": True,
                "strip_audio_tags": True,
                "syntax_highlight_theme": "light",
                "text_contents": {
                    "main_label": "test-value",
                    "start_call": "test-value",
                    "start_chat": "test-value",
                    "new_call": "test-value",
                    "resume_call": "test-value",
                    "end_call": "test-value",
                    "end_chat": "test-value",
                    "mute_microphone": "test-value",
                    "change_language": "test-value",
                    "collapse": "test-value",
                    "expand": "test-value",
                    "expand_widget": "test-value",
                    "collapse_widget": "test-value",
                    "dismiss": "test-value",
                    "open_chat": "test-value",
                    "copied": "test-value",
                    "accept_terms": "test-value",
                    "dismiss_terms": "test-value",
                    "end_chat_confirmation_title": "test-value",
                    "end_chat_confirmation_description": "test-value",
                    "end_call_confirmation_title": "test-value",
                    "end_call_confirmation_description": "test-value",
                    "end_call_confirm": "test-value",
                    "cancel_end_confirmation": "test-value",
                    "listening_status": "test-value",
                    "speaking_status": "test-value",
                    "connecting_status": "test-value",
                    "reconnecting_status": "test-value",
                    "chatting_status": "test-value",
                    "queue_waiting_status": "test-value",
                    "queue_waiting_status_short": "test-value",
                    "input_label": "test-value",
                    "input_placeholder": "test-value",
                    "input_placeholder_text_only": "test-value",
                    "input_placeholder_new_conversation": "test-value",
                    "user_ended_conversation": "test-value",
                    "agent_ended_conversation": "test-value",
                    "conversation_id": "test-value",
                    "error_occurred": "test-value",
                    "queue_timed_out": "test-value",
                    "copy_id": "test-value",
                    "initiate_feedback": "test-value",
                    "request_follow_up_feedback": "test-value",
                    "thanks_for_feedback": "test-value",
                    "thanks_for_feedback_details": "test-value",
                    "follow_up_feedback_placeholder": "test-value",
                    "submit": "test-value",
                    "go_back": "test-value",
                    "send_message": "test-value",
                    "text_mode": "test-value",
                    "voice_mode": "test-value",
                    "voice_mode_label": "test-value",
                    "text_mode_label": "test-value",
                    "switched_to_text_mode": "test-value",
                    "switched_to_voice_mode": "test-value",
                    "copy": "test-value",
                    "download": "test-value",
                    "wrap": "test-value",
                    "agent_working": "test-value",
                    "agent_done": "test-value",
                    "agent_error": "test-value",
                    "attach_file": "test-value",
                    "remove_file": "test-value",
                    "file_upload_error": "test-value",
                    "file_type_unsupported": "test-value",
                    "file_too_large": "test-value",
                    "file_limit_reached": "test-value",
                    "typing_indicator": "test-value",
                    "thinking_status": "test-value",
                    "rich_content_unavailable": "test-value",
                    "carousel_previous": "test-value",
                    "carousel_next": "test-value",
                    "new_message": "test-value",
                    "new_messages": "test-value",
                },
                "styles": {
                    "base": "test-value",
                    "base_hover": "test-value",
                    "base_active": "test-value",
                    "base_border": "test-value",
                    "base_subtle": "test-value",
                    "base_primary": "test-value",
                    "base_error": "test-value",
                    "accent": "test-value",
                    "accent_hover": "test-value",
                    "accent_active": "test-value",
                    "accent_border": "test-value",
                    "accent_subtle": "test-value",
                    "accent_primary": "test-value",
                    "launcher_base": "test-value",
                    "launcher_base_hover": "test-value",
                    "launcher_base_active": "test-value",
                    "launcher_base_border": "test-value",
                    "launcher_base_subtle": "test-value",
                    "launcher_base_primary": "test-value",
                    "launcher_accent": "test-value",
                    "launcher_accent_hover": "test-value",
                    "launcher_accent_active": "test-value",
                    "launcher_accent_primary": "test-value",
                    "overlay_padding": 1,
                    "button_radius": 1,
                    "input_radius": 1,
                    "bubble_radius": 1,
                    "sheet_radius": 1,
                    "compact_sheet_radius": 1,
                    "dropdown_sheet_radius": 1,
                },
                "show_resize_button": True,
                "end_confirmation_enabled": True,
                "mobile_fullscreen": True,
                "transcript_speech_sync_enabled": True,
                "layout": "default",
                "language": "test-value",
                "supported_language_overrides": ["test-value"],
                "language_presets": {
                    "key": {
                        "first_message": "test-value",
                        "terms_text": "test-value",
                        "terms_html": "test-value",
                        "terms_key": "test-value",
                    }
                },
                "text_only": True,
                "supports_text_only": True,
                "first_message": "test-value",
                "use_rtc": True,
                "file_input_config": {
                    "enabled": True,
                    "max_files_in_memory": 1,
                    "max_files_per_conversation": 1,
                },
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.widget

    result = service.get(agent_id="test-value", conversation_signature="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/agents/test-value/widget"
    assert captured.query.get("conversation_signature") == ["test-value"]
    assert result is not None
