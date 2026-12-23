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


def test_convert_sends_real_wire_request(transport):
    stub = transport(200, {"status": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).studio.projects.chapters

    result = service.convert(
        project_id="test-value", chapter_id="test-value", regenerate_outdated=True
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/studio/projects/test-value/chapters/test-value/convert"
    assert captured.query.get("regenerate_outdated") == ["true"]
    assert result is not None


def test_list_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "chapters": [
                {
                    "chapter_id": "test-value",
                    "name": "test-value",
                    "last_conversion_date_unix": 1,
                    "conversion_progress": 1,
                    "can_be_downloaded": True,
                    "state": "default",
                    "has_video": True,
                    "has_visual_content": True,
                    "voice_ids": ["test-value"],
                    "statistics": {
                        "characters_unconverted": 1,
                        "characters_converted": 1,
                        "paragraphs_converted": 1,
                        "paragraphs_unconverted": 1,
                        "credits_needed_to_convert": 1,
                    },
                    "last_conversion_error": "test-value",
                }
            ]
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).studio.projects.chapters

    result = service.list(project_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/studio/projects/test-value/chapters"
    assert result is not None


def test_create_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "chapter": {
                "chapter_id": "test-value",
                "name": "test-value",
                "last_conversion_date_unix": 1,
                "conversion_progress": 1,
                "can_be_downloaded": True,
                "state": "default",
                "has_video": True,
                "has_visual_content": True,
                "voice_ids": ["test-value"],
                "statistics": {
                    "characters_unconverted": 1,
                    "characters_converted": 1,
                    "paragraphs_converted": 1,
                    "paragraphs_unconverted": 1,
                    "credits_needed_to_convert": 1,
                },
                "last_conversion_error": "test-value",
                "content": {
                    "blocks": [
                        {
                            "block_id": "test-value",
                            "nodes": [
                                {
                                    "type": "tts_node",
                                    "project_voice_ref_id": "test-value",
                                    "text": "test-value",
                                    "voice_id": "test-value",
                                }
                            ],
                        }
                    ]
                },
            }
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).studio.projects.chapters

    result = service.create(
        project_id="test-value", name="test-value", from_url="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/studio/projects/test-value/chapters"
    assert captured.json_body == {"name": "test-value", "from_url": "test-value"}
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "chapter_id": "test-value",
            "name": "test-value",
            "last_conversion_date_unix": 1,
            "conversion_progress": 1,
            "can_be_downloaded": True,
            "state": "default",
            "has_video": True,
            "has_visual_content": True,
            "voice_ids": ["test-value"],
            "statistics": {
                "characters_unconverted": 1,
                "characters_converted": 1,
                "paragraphs_converted": 1,
                "paragraphs_unconverted": 1,
                "credits_needed_to_convert": 1,
                "voice_statistics": [
                    {
                        "project_voice_ref_id": "test-value",
                        "characters_unconverted": 1,
                        "characters_converted": 1,
                        "credits_needed_to_convert": 1,
                        "voice_id": "test-value",
                    }
                ],
            },
            "last_conversion_error": "test-value",
            "content": {
                "blocks": [
                    {
                        "block_id": "test-value",
                        "nodes": [
                            {
                                "type": "tts_node",
                                "project_voice_ref_id": "test-value",
                                "text": "test-value",
                                "voice_id": "test-value",
                            }
                        ],
                    }
                ]
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).studio.projects.chapters

    result = service.get(project_id="test-value", chapter_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/studio/projects/test-value/chapters/test-value"
    assert result is not None


def test_update_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "chapter": {
                "chapter_id": "test-value",
                "name": "test-value",
                "last_conversion_date_unix": 1,
                "conversion_progress": 1,
                "can_be_downloaded": True,
                "state": "default",
                "has_video": True,
                "has_visual_content": True,
                "voice_ids": ["test-value"],
                "statistics": {
                    "characters_unconverted": 1,
                    "characters_converted": 1,
                    "paragraphs_converted": 1,
                    "paragraphs_unconverted": 1,
                    "credits_needed_to_convert": 1,
                },
                "last_conversion_error": "test-value",
                "content": {
                    "blocks": [
                        {
                            "block_id": "test-value",
                            "nodes": [
                                {
                                    "type": "tts_node",
                                    "project_voice_ref_id": "test-value",
                                    "text": "test-value",
                                    "voice_id": "test-value",
                                }
                            ],
                        }
                    ]
                },
            }
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).studio.projects.chapters

    result = service.update(
        project_id="test-value",
        chapter_id="test-value",
        name="test-value",
        content={
            "blocks": [
                {
                    "sub_type": "p",
                    "nodes": [
                        {
                            "type": "tts_node",
                            "text": "test-value",
                            "voice_id": "test-value",
                        }
                    ],
                    "block_id": "test-value",
                }
            ]
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/studio/projects/test-value/chapters/test-value"
    assert captured.json_body == {
        "name": "test-value",
        "content": {
            "blocks": [
                {
                    "sub_type": "p",
                    "nodes": [
                        {
                            "type": "tts_node",
                            "text": "test-value",
                            "voice_id": "test-value",
                        }
                    ],
                    "block_id": "test-value",
                }
            ]
        },
    }
    assert result is not None


def test_delete_sends_real_wire_request(transport):
    stub = transport(200, {"status": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).studio.projects.chapters

    result = service.delete(project_id="test-value", chapter_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert captured.path == "/v1/studio/projects/test-value/chapters/test-value"
    assert result is not None
