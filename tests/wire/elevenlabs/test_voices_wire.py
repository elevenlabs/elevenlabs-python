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


def test_get_sends_real_wire_request(transport):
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
    service = BaseElevenLabs(base_url=BASE_URL).voices

    result = service.get(voice_id="test-value", with_settings=True)

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/voices/test-value"
    assert captured.query.get("with_settings") == ["true"]
    assert result is not None


def test_delete_sends_real_wire_request(transport):
    stub = transport(200, {"status": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).voices

    result = service.delete(voice_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert captured.path == "/v1/voices/test-value"
    assert result is not None


def test_search_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "voices": [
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
                            "trim_start": 1,
                            "trim_end": 1,
                        }
                    ],
                    "category": "generated",
                    "fine_tuning": {
                        "is_allowed_to_fine_tune": True,
                        "verification_failures": ["test-value"],
                        "verification_attempts_count": 1,
                        "manual_verification_requested": True,
                        "language": "test-value",
                        "progress": {"key": 1},
                        "message": {"key": "test-value"},
                        "dataset_duration_seconds": 1,
                        "slice_ids": ["test-value"],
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
                        "reader_app_enabled": True,
                        "image_url": "test-value",
                        "ban_reason": "test-value",
                        "liked_by_count": 1,
                        "cloned_by_count": 1,
                        "name": "test-value",
                        "description": "test-value",
                        "labels": {"key": "test-value"},
                        "review_message": "test-value",
                        "enabled_in_library": True,
                        "instagram_username": "test-value",
                        "twitter_username": "test-value",
                        "youtube_username": "test-value",
                        "tiktok_username": "test-value",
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
                }
            ],
            "has_more": True,
            "total_count": 1,
            "next_page_token": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).voices

    result = service.search(
        next_page_token="test-value",
        page_size=1,
        search="test-value",
        sort="test-value",
        sort_direction="test-value",
        voice_type="test-value",
        category="test-value",
        fine_tuning_state="test-value",
        collection_id="test-value",
        gender="test-value",
        age="test-value",
        language=["test-value"],
        accent="test-value",
        use_cases=["test-value"],
        min_notice_period_days=1,
        include_custom_rates=True,
        include_live_moderated=True,
        high_quality=True,
        include_total_count=True,
        voice_ids=["test-value"],
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v2/voices"
    assert captured.query.get("next_page_token") == ["test-value"]
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("search") == ["test-value"]
    assert captured.query.get("sort") == ["test-value"]
    assert captured.query.get("sort_direction") == ["test-value"]
    assert captured.query.get("voice_type") == ["test-value"]
    assert captured.query.get("category") == ["test-value"]
    assert captured.query.get("fine_tuning_state") == ["test-value"]
    assert captured.query.get("collection_id") == ["test-value"]
    assert captured.query.get("gender") == ["test-value"]
    assert captured.query.get("age") == ["test-value"]
    assert captured.query.get("language") == ["test-value"]
    assert captured.query.get("accent") == ["test-value"]
    assert captured.query.get("use_cases") == ["test-value"]
    assert captured.query.get("min_notice_period_days") == ["1"]
    assert captured.query.get("include_custom_rates") == ["true"]
    assert captured.query.get("include_live_moderated") == ["true"]
    assert captured.query.get("high_quality") == ["true"]
    assert captured.query.get("include_total_count") == ["true"]
    assert captured.query.get("voice_ids") == ["test-value"]
    assert result is not None


def test_replicate_to_isolated_environment_sends_real_wire_request(transport):
    stub = transport(200, {"voice_id": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).voices

    result = service.replicate_to_isolated_environment(
        voice_id="test-value", target_workspace_id="test-value", preserve_voice_id=True
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/voices/test-value/replicate-to-isolated-environment"
    assert captured.json_body == {
        "target_workspace_id": "test-value",
        "preserve_voice_id": True,
    }
    assert result is not None


def test_share_sends_real_wire_request(transport):
    stub = transport(200, {"voice_id": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).voices

    result = service.share(
        public_user_id="test-value",
        voice_id="test-value",
        new_name="test-value",
        bookmarked=True,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/voices/add/test-value/test-value"
    assert captured.json_body == {"new_name": "test-value", "bookmarked": True}
    assert result is not None


def test_get_shared_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "voices": [
                {
                    "public_owner_id": "test-value",
                    "voice_id": "test-value",
                    "date_unix": 1,
                    "name": "test-value",
                    "accent": "test-value",
                    "gender": "test-value",
                    "age": "test-value",
                    "descriptive": "test-value",
                    "use_case": "test-value",
                    "category": "generated",
                    "language": "test-value",
                    "locale": "test-value",
                    "description": "test-value",
                    "preview_url": "test-value",
                    "usage_character_count_1y": 1,
                    "usage_character_count_7d": 1,
                    "play_api_usage_character_count_1y": 1,
                    "cloned_by_count": 1,
                    "rate": 1,
                    "fiat_rate": 1,
                    "free_users_allowed": True,
                    "live_moderation_enabled": True,
                    "featured": True,
                    "verified_languages": [
                        {
                            "language": "test-value",
                            "model_id": "test-value",
                            "accent": "test-value",
                            "locale": "test-value",
                            "preview_url": "test-value",
                        }
                    ],
                    "notice_period": 1,
                    "instagram_username": "test-value",
                    "twitter_username": "test-value",
                    "youtube_username": "test-value",
                    "tiktok_username": "test-value",
                    "image_url": "test-value",
                    "is_added_by_user": True,
                    "is_bookmarked": True,
                    "add_blocked_reason": "custom_rates_disabled_by_workspace",
                }
            ],
            "has_more": True,
            "total_count": 1,
            "last_sort_id": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).voices

    result = service.get_shared(
        page_size=1,
        category="professional",
        gender="test-value",
        age="test-value",
        accent="test-value",
        language="test-value",
        locale="test-value",
        search="test-value",
        use_cases=["test-value"],
        descriptives=["test-value"],
        featured=True,
        min_notice_period_days=1,
        include_custom_rates=True,
        include_live_moderated=True,
        reader_app_enabled=True,
        owner_id="test-value",
        sort="created_date",
        page=1,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/shared-voices"
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("category") == ["professional"]
    assert captured.query.get("gender") == ["test-value"]
    assert captured.query.get("age") == ["test-value"]
    assert captured.query.get("accent") == ["test-value"]
    assert captured.query.get("language") == ["test-value"]
    assert captured.query.get("locale") == ["test-value"]
    assert captured.query.get("search") == ["test-value"]
    assert captured.query.get("use_cases") == ["test-value"]
    assert captured.query.get("descriptives") == ["test-value"]
    assert captured.query.get("featured") == ["true"]
    assert captured.query.get("min_notice_period_days") == ["1"]
    assert captured.query.get("include_custom_rates") == ["true"]
    assert captured.query.get("include_live_moderated") == ["true"]
    assert captured.query.get("reader_app_enabled") == ["true"]
    assert captured.query.get("owner_id") == ["test-value"]
    assert captured.query.get("sort") == ["created_date"]
    assert captured.query.get("page") == ["1"]
    assert result is not None
