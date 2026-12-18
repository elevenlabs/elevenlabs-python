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


def test_convert_with_timestamps_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "audio_base64": "test-value",
            "alignment": {
                "characters": ["test-value"],
                "character_start_times_seconds": [1],
                "character_end_times_seconds": [1],
            },
            "normalized_alignment": {
                "characters": ["test-value"],
                "character_start_times_seconds": [1],
                "character_end_times_seconds": [1],
            },
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).text_to_speech

    result = service.convert_with_timestamps(
        voice_id="test-value",
        enable_logging=True,
        optimize_streaming_latency=1,
        output_format="alaw_8000",
        text="test-value",
        model_id="test-value",
        language_code="test-value",
        voice_settings={
            "stability": 0,
            "use_speaker_boost": True,
            "similarity_boost": 0,
            "style": 1,
            "speed": 1,
            "clone_strength": 0,
        },
        pronunciation_dictionary_locators=[
            {"pronunciation_dictionary_id": "test-value", "version_id": "test-value"}
        ],
        seed=1,
        previous_text="test-value",
        next_text="test-value",
        previous_request_ids=["test-value"],
        next_request_ids=["test-value"],
        use_pvc_as_ivc=True,
        apply_text_normalization="auto",
        apply_language_text_normalization=True,
        audio_effects={
            "filter_preset_id": "test-value",
            "distance": 0,
            "environment_id": "test-value",
            "background_noise_id": "test-value",
            "send_level": 0,
            "pan": -1,
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/text-to-speech/test-value/with-timestamps"
    assert captured.query.get("enable_logging") == ["true"]
    assert captured.query.get("optimize_streaming_latency") == ["1"]
    assert captured.query.get("output_format") == ["alaw_8000"]
    assert captured.json_body == {
        "text": "test-value",
        "model_id": "test-value",
        "language_code": "test-value",
        "voice_settings": {
            "stability": 0,
            "use_speaker_boost": True,
            "similarity_boost": 0,
            "style": 1,
            "speed": 1,
            "clone_strength": 0,
        },
        "pronunciation_dictionary_locators": [
            {"pronunciation_dictionary_id": "test-value", "version_id": "test-value"}
        ],
        "seed": 1,
        "previous_text": "test-value",
        "next_text": "test-value",
        "previous_request_ids": ["test-value"],
        "next_request_ids": ["test-value"],
        "use_pvc_as_ivc": True,
        "apply_text_normalization": "auto",
        "apply_language_text_normalization": True,
        "audio_effects": {
            "filter_preset_id": "test-value",
            "distance": 0,
            "environment_id": "test-value",
            "background_noise_id": "test-value",
            "send_level": 0,
            "pan": -1,
        },
    }
    assert result is not None
