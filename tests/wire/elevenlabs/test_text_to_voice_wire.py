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


def test_create_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "voice_id": "test-value",
            "name": "test-value",
            "samples": [
                {
                    "sample_id": "test-value",
                    "file_name": "test-value",
                    "mime_type": "test-value",
                    "size_bytes": 1,
                    "hash": "test-value",
                    "duration_secs": 1,
                    "remove_background_noise": True,
                    "has_isolated_audio": True,
                    "has_isolated_audio_preview": True,
                    "speaker_separation": {
                        "voice_id": "test-value",
                        "sample_id": "test-value",
                        "status": "not_started",
                        "selected_speaker_ids": ["test-value"],
                    },
                    "trim_start": 1,
                    "trim_end": 1,
                }
            ],
            "category": "generated",
            "fine_tuning": {
                "is_allowed_to_fine_tune": True,
                "state": {"key": "not_started"},
                "verification_failures": ["test-value"],
                "verification_attempts_count": 1,
                "manual_verification_requested": True,
                "language": "test-value",
                "progress": {"key": 1},
                "message": {"key": "test-value"},
                "dataset_duration_seconds": 1,
                "verification_attempts": [
                    {
                        "text": "test-value",
                        "date_unix": 1,
                        "accepted": True,
                        "similarity": 1,
                        "levenshtein_distance": 1,
                    }
                ],
                "slice_ids": ["test-value"],
                "manual_verification": {
                    "extra_text": "test-value",
                    "request_time_unix": 1,
                    "files": [
                        {
                            "file_id": "test-value",
                            "file_name": "test-value",
                            "mime_type": "test-value",
                            "size_bytes": 1,
                            "upload_date_unix": 1,
                        }
                    ],
                },
                "max_verification_attempts": 1,
                "next_max_verification_attempts_reset_unix_ms": 1,
                "finetuning_state": {},
            },
            "labels": {"key": "test-value"},
            "description": "test-value",
            "preview_url": "test-value",
            "available_for_tiers": ["test-value"],
            "settings": {
                "stability": 0,
                "use_speaker_boost": True,
                "similarity_boost": 0,
                "style": 1,
                "speed": 1,
                "clone_strength": 0,
            },
            "sharing": {
                "status": "enabled",
                "history_item_sample_id": "test-value",
                "date_unix": 1,
                "whitelisted_emails": ["test-value"],
                "public_owner_id": "test-value",
                "original_voice_id": "test-value",
                "financial_rewards_enabled": True,
                "free_users_allowed": True,
                "live_moderation_enabled": True,
                "rate": 1,
                "fiat_rate": 1,
                "notice_period": 1,
                "disable_at_unix": 1,
                "voice_mixing_allowed": True,
                "featured": True,
                "category": "generated",
                "reader_app_enabled": True,
                "image_url": "test-value",
                "ban_reason": "test-value",
                "liked_by_count": 1,
                "cloned_by_count": 1,
                "name": "test-value",
                "description": "test-value",
                "labels": {"key": "test-value"},
                "review_status": "not_requested",
                "review_message": "test-value",
                "enabled_in_library": True,
                "instagram_username": "test-value",
                "twitter_username": "test-value",
                "youtube_username": "test-value",
                "tiktok_username": "test-value",
                "moderation_check": {
                    "date_checked_unix": 1,
                    "name_value": "test-value",
                    "name_check": True,
                    "description_value": "test-value",
                    "description_check": True,
                    "sample_ids": ["test-value"],
                    "sample_checks": [1],
                    "captcha_ids": ["test-value"],
                    "captcha_checks": [1],
                },
                "reader_restricted_on": [
                    {"resource_type": "read", "resource_id": "test-value"}
                ],
            },
            "high_quality_base_model_ids": ["test-value"],
            "verified_languages": [
                {
                    "language": "test-value",
                    "model_id": "test-value",
                    "accent": "test-value",
                    "locale": "test-value",
                    "preview_url": "test-value",
                }
            ],
            "collection_ids": ["test-value"],
            "safety_control": "NONE",
            "voice_verification": {
                "requires_verification": True,
                "is_verified": True,
                "verification_failures": ["test-value"],
                "verification_attempts_count": 1,
                "language": "test-value",
                "verification_attempts": [
                    {
                        "text": "test-value",
                        "date_unix": 1,
                        "accepted": True,
                        "similarity": 1,
                        "levenshtein_distance": 1,
                    }
                ],
            },
            "permission_on_resource": "test-value",
            "is_owner": True,
            "is_legacy": True,
            "is_mixed": True,
            "favorited_at_unix": 1,
            "created_at_unix": 1,
            "is_bookmarked": True,
            "recording_quality": "studio",
            "labelling_status": "in_review",
            "recording_quality_reason": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).text_to_voice

    result = service.create(
        voice_name="test-value",
        voice_description="test-valuexxxxxxxxxx",
        generated_voice_id="test-value",
        labels={"key": "test-value"},
        played_not_selected_voice_ids=["test-value"],
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/text-to-voice"
    assert captured.json_body == {
        "voice_name": "test-value",
        "voice_description": "test-valuexxxxxxxxxx",
        "generated_voice_id": "test-value",
        "labels": {"key": "test-value"},
        "played_not_selected_voice_ids": ["test-value"],
    }
    assert result is not None


def test_design_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "previews": [
                {
                    "audio_base_64": "test-value",
                    "generated_voice_id": "test-value",
                    "media_type": "test-value",
                    "duration_secs": 1,
                    "language": "test-value",
                }
            ],
            "text": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).text_to_voice

    result = service.design(
        output_format="mp3_22050_32",
        voice_description="test-valuexxxxxxxxxx",
        model_id="eleven_multilingual_ttv_v2",
        text="test-valuexxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
        auto_generate_text=True,
        loudness=-1,
        seed=0,
        guidance_scale=0,
        stream_previews=True,
        should_enhance=True,
        remixing_session_id="test-value",
        remixing_session_iteration_id="test-value",
        quality=-1,
        reference_audio_base_64="test-value",
        prompt_strength=0,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/text-to-voice/design"
    assert captured.query.get("output_format") == ["mp3_22050_32"]
    assert captured.json_body == {
        "voice_description": "test-valuexxxxxxxxxx",
        "model_id": "eleven_multilingual_ttv_v2",
        "text": "test-valuexxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
        "auto_generate_text": True,
        "loudness": -1,
        "seed": 0,
        "guidance_scale": 0,
        "stream_previews": True,
        "should_enhance": True,
        "remixing_session_id": "test-value",
        "remixing_session_iteration_id": "test-value",
        "quality": -1,
        "reference_audio_base64": "test-value",
        "prompt_strength": 0,
    }
    assert result is not None


def test_remix_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "previews": [
                {
                    "audio_base_64": "test-value",
                    "generated_voice_id": "test-value",
                    "media_type": "test-value",
                    "duration_secs": 1,
                    "language": "test-value",
                }
            ],
            "text": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).text_to_voice

    result = service.remix(
        voice_id="test-value",
        output_format="mp3_22050_32",
        voice_description="test-value",
        text="test-valuexxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
        auto_generate_text=True,
        loudness=-1,
        seed=0,
        guidance_scale=0,
        stream_previews=True,
        remixing_session_id="test-value",
        remixing_session_iteration_id="test-value",
        prompt_strength=0,
        model_id="eleven_ttv_v3",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/text-to-voice/test-value/remix"
    assert captured.query.get("output_format") == ["mp3_22050_32"]
    assert captured.json_body == {
        "voice_description": "test-value",
        "text": "test-valuexxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
        "auto_generate_text": True,
        "loudness": -1,
        "seed": 0,
        "guidance_scale": 0,
        "stream_previews": True,
        "remixing_session_id": "test-value",
        "remixing_session_iteration_id": "test-value",
        "prompt_strength": 0,
        "model_id": "eleven_ttv_v3",
    }
    assert result is not None
