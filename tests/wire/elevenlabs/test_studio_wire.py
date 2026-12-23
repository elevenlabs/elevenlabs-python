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


def test_create_podcast_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "project": {
                "project_id": "test-value",
                "name": "test-value",
                "create_date_unix": 1,
                "created_by_user_id": "test-value",
                "default_title_voice_ref_id": "test-value",
                "default_paragraph_voice_ref_id": "test-value",
                "default_model_id": "test-value",
                "last_conversion_date_unix": 1,
                "can_be_downloaded": True,
                "title": "test-value",
                "author": "test-value",
                "description": "test-value",
                "genres": ["test-value"],
                "cover_image_url": "test-value",
                "target_audience": "children",
                "language": "test-value",
                "content_type": "test-value",
                "original_publication_date": "test-value",
                "mature_content": True,
                "isbn_number": "test-value",
                "volume_normalization": True,
                "state": "creating",
                "access_level": "admin",
                "fiction": "fiction",
                "quality_check_on": True,
                "quality_check_on_when_bulk_convert": True,
                "creation_meta": {
                    "creation_progress": 1,
                    "status": "draft",
                    "type": "blank",
                },
                "source_type": "blank",
                "chapters_enabled": True,
                "captions_enabled": True,
                "caption_style": {
                    "text_font": "test-value",
                    "text_scale": 1,
                    "text_color": "test-value",
                    "background_enabled": True,
                    "background_color": "test-value",
                    "background_opacity": 1,
                    "background_blur": 1,
                    "background_border_radius": 1,
                    "word_highlights_enabled": True,
                    "word_highlights_color": "test-value",
                    "word_highlights_background_color": "test-value",
                    "word_highlights_opacity": 1,
                    "word_highlights_border_radius": 1,
                    "word_highlights_blur": 1,
                    "cursor_enabled": True,
                    "width_pct": 1,
                    "auto_break_enabled": True,
                    "max_lines_per_section": 1,
                    "max_words_per_line": 1,
                },
                "caption_style_template_overrides": {
                    "key": {
                        "text_font": "test-value",
                        "text_scale": 1,
                        "text_color": "test-value",
                        "background_enabled": True,
                        "background_color": "test-value",
                        "background_opacity": 1,
                        "background_blur": 1,
                        "background_border_radius": 1,
                        "word_highlights_enabled": True,
                        "word_highlights_color": "test-value",
                        "word_highlights_background_color": "test-value",
                        "word_highlights_opacity": 1,
                        "word_highlights_border_radius": 1,
                        "word_highlights_blur": 1,
                        "cursor_enabled": True,
                        "width_pct": 1,
                        "auto_break_enabled": True,
                        "max_lines_per_section": 1,
                        "max_words_per_line": 1,
                    }
                },
                "public_share_id": "test-value",
                "aspect_ratio": "16:9",
                "agent_settings": {},
                "default_title_voice_id": "test-value",
                "default_paragraph_voice_id": "test-value",
            }
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).studio

    result = service.create_podcast(
        safety_identifier="test-value",
        model_id="test-value",
        mode={
            "type": "conversation",
            "conversation": {
                "host_voice_id": "test-value",
                "guest_voice_id": "test-value",
            },
        },
        source={"type": "text", "text": "test-value"},
        quality_preset="standard",
        duration_scale="short",
        language="te",
        intro="test-value",
        outro="test-value",
        instructions_prompt="test-value",
        highlights=["test-value"],
        callback_url="test-value",
        apply_text_normalization="auto",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/studio/podcasts"
    assert captured.headers.get("safety-identifier") == "test-value"
    assert captured.json_body == {
        "model_id": "test-value",
        "mode": {
            "type": "conversation",
            "conversation": {
                "host_voice_id": "test-value",
                "guest_voice_id": "test-value",
            },
        },
        "source": {"type": "text", "text": "test-value"},
        "quality_preset": "standard",
        "duration_scale": "short",
        "language": "te",
        "intro": "test-value",
        "outro": "test-value",
        "instructions_prompt": "test-value",
        "highlights": ["test-value"],
        "callback_url": "test-value",
        "apply_text_normalization": "auto",
    }
    assert result is not None
