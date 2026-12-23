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
            "projects": [
                {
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
            ]
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).studio.projects

    result = service.list()

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/studio/projects"
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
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
                "template": {
                    "key": "test-value",
                    "label": "test-value",
                    "requires_high_fps": True,
                },
                "text_font": "test-value",
                "text_scale": 1,
                "text_color": "test-value",
                "text_align": "start",
                "text_style": "normal",
                "text_weight": "normal",
                "text_transform": "none",
                "text_blend_mode": "normal",
                "text_shadow": {
                    "enabled": True,
                    "color": "test-value",
                    "opacity": 1,
                    "blur": 1,
                    "offset_x": 1,
                    "offset_y": 1,
                },
                "text_outline": {
                    "enabled": True,
                    "color": "test-value",
                    "opacity": 1,
                    "width": 1,
                },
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
                "section_animation": {"enter_type": "none", "exit_type": "none"},
                "word_animation": {"enter_type": "none", "exit_type": "none"},
                "character_animation": {"enter_type": "none", "exit_type": "none"},
                "cursor_enabled": True,
                "width_pct": 1,
                "horizontal_placement": {"align": "left", "translate_pct": 1},
                "vertical_placement": {"align": "top", "translate_pct": 1},
                "auto_break_enabled": True,
                "max_lines_per_section": 1,
                "max_words_per_line": 1,
            },
            "caption_style_template_overrides": {
                "key": {
                    "template": {
                        "key": "test-value",
                        "label": "test-value",
                        "requires_high_fps": True,
                    },
                    "text_font": "test-value",
                    "text_scale": 1,
                    "text_color": "test-value",
                    "text_align": "start",
                    "text_style": "normal",
                    "text_weight": "normal",
                    "text_transform": "none",
                    "text_blend_mode": "normal",
                    "text_shadow": {
                        "enabled": True,
                        "color": "test-value",
                        "opacity": 1,
                        "blur": 1,
                        "offset_x": 1,
                        "offset_y": 1,
                    },
                    "text_outline": {
                        "enabled": True,
                        "color": "test-value",
                        "opacity": 1,
                        "width": 1,
                    },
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
                    "section_animation": {"enter_type": "none", "exit_type": "none"},
                    "word_animation": {"enter_type": "none", "exit_type": "none"},
                    "character_animation": {"enter_type": "none", "exit_type": "none"},
                    "cursor_enabled": True,
                    "width_pct": 1,
                    "horizontal_placement": {"align": "left", "translate_pct": 1},
                    "vertical_placement": {"align": "top", "translate_pct": 1},
                    "auto_break_enabled": True,
                    "max_lines_per_section": 1,
                    "max_words_per_line": 1,
                }
            },
            "public_share_id": "test-value",
            "aspect_ratio": "16:9",
            "agent_settings": {"tool_settings": {"key": {"skip_confirmation": True}}},
            "quality_preset": "standard",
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
            ],
            "pronunciation_dictionary_versions": [
                {
                    "version_id": "test-value",
                    "version_rules_num": 1,
                    "pronunciation_dictionary_id": "test-value",
                    "dictionary_name": "test-value",
                    "version_name": "test-value",
                    "permission_on_resource": "admin",
                    "created_by": "test-value",
                    "creation_time_unix": 1,
                    "archived_time_unix": 1,
                }
            ],
            "pronunciation_dictionary_locators": [
                {
                    "pronunciation_dictionary_id": "test-value",
                    "version_id": "test-value",
                }
            ],
            "apply_text_normalization": "auto",
            "experimental": {"key": {}},
            "assets": [
                {
                    "video_id": "test-value",
                    "filename": "test-value",
                    "signed_url": "test-value",
                    "signed_preview_url": "test-value",
                    "offset_ms": 1,
                    "duration_ms": 1,
                    "volume_gain_db": 1,
                    "muted": True,
                    "fade_in_ms": 1,
                    "fade_out_ms": 1,
                    "width": 1,
                    "height": 1,
                    "codec": "test-value",
                    "order": "test-value",
                    "created_at_ms": 1,
                    "updated_at_ms": 1,
                    "error": "test-value",
                    "thumbnail_interval_seconds": 1,
                    "thumbnail_size": [1, 1],
                    "thumbnail_sheets": [
                        {
                            "start_thumbnail_index": 1,
                            "thumbnail_count": 1,
                            "signed_cloud_url": "test-value",
                        }
                    ],
                    "start_time_ms": 1,
                    "end_time_ms": 1,
                    "asset_preview_signed_url": "test-value",
                    "source_video_id": "test-value",
                    "source_asset_id": "test-value",
                    "source_platform_asset_id": "test-value",
                    "speech_imported": True,
                    "audio_track_ready": True,
                    "export_format_ready": True,
                    "current_snapshot_id": "test-value",
                    "playback_speed": 1,
                    "opacity": 0,
                    "track_id": "test-value",
                    "preview_job_progress": 1,
                    "import_speech_progress": 1,
                    "type": "video",
                }
            ],
            "voices": [
                {
                    "project_voice_ref_id": "test-value",
                    "voice_id": "test-value",
                    "alias": "test-value",
                    "stability": 1,
                    "similarity_boost": 1,
                    "style": 1,
                    "is_pinned": True,
                    "use_speaker_boost": True,
                    "volume_gain": 1,
                    "speed": 1,
                }
            ],
            "base_voices": [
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
            "publishing_read": {
                "read_id": "test-value",
                "created_at_unix": 1,
                "updated_at_unix": 1,
                "word_count": 1,
                "char_count": 1,
                "chapters": [
                    {
                        "chapter_name": "test-value",
                        "word_count": 1,
                        "char_count": 1,
                        "starting_char_offset": 1,
                        "has_parsed_html": True,
                        "has_summary": True,
                        "duration_seconds": 1,
                        "file_number": "test-value",
                        "is_fallback_name": True,
                        "chapter_id": "test-value",
                    }
                ],
                "title": "test-value",
                "author": "test-value",
                "description": "test-value",
                "article_image_url": "test-value",
                "language": "test-value",
                "locale": "test-value",
                "display_mode": "text",
                "genre": ["Fantasy"],
                "fiction": "test-value",
                "content_type": "test-value",
                "original_file_type": "test-value",
                "target_audience": "children",
                "mature_content": True,
                "safesearch_adult": True,
                "origin": "test-value",
                "publication_date": "test-value",
                "isbn": "test-value",
                "ean": "test-value",
                "legal_terms": {
                    "terms": "test-value",
                    "start_date": "test-value",
                    "end_date": "test-value",
                },
                "content_guidelines_terms": {
                    "terms": "test-value",
                    "start_date": "test-value",
                    "end_date": "test-value",
                },
                "last_updated_from_project_unix": 1,
                "publishing_project_id": "test-value",
                "publishing_state": "test-value",
                "publisher_profile_id": "test-value",
                "quality_score": 1,
                "publisher": "test-value",
                "copyright": "test-value",
                "subtitle": "test-value",
                "distribution_territories": ["test-value"],
                "edition": "test-value",
                "contributors": [
                    {
                        "name": "test-value",
                        "role": "test-value",
                        "bio": "test-value",
                        "profile_id": "test-value",
                    }
                ],
                "payout_type": "none",
                "list_price": 1,
                "currency": "usd",
                "original_audio_project_export_id": "test-value",
                "original_audio_document_id": "test-value",
                "series_id": "test-value",
                "volume": 1,
                "published_at_unix": 1,
                "read_slug": "test-value",
                "preview_audio_object": {
                    "voice_id": "test-value",
                    "text": "test-value",
                    "audio_url": "test-value",
                    "hls_manifest_url": "test-value",
                    "dash_manifest_url": "test-value",
                    "is_auto_generated": True,
                    "generated_at_unix": 1,
                },
                "sample_config": {
                    "is_sample": True,
                    "parent_id": "test-value",
                    "chapter_ids": ["test-value"],
                },
                "review": {
                    "review_status": "approved",
                    "reviewed_at_unix": 1,
                    "reviewed_by": "test-value",
                    "scores_breakdown": {"key": 1},
                    "rejected_details": "test-value",
                    "explanation": "test-value",
                },
                "voice_id": "test-value",
                "can_use_assistant": True,
                "is_voice_changer_on": True,
                "restricted_to_user_email_domains": ["test-value"],
            },
            "default_title_voice_id": "test-value",
            "default_paragraph_voice_id": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).studio.projects

    result = service.get(project_id="test-value", share_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/studio/projects/test-value"
    assert captured.query.get("share_id") == ["test-value"]
    assert result is not None


def test_update_sends_real_wire_request(transport):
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
    service = BaseElevenLabs(base_url=BASE_URL).studio.projects

    result = service.update(
        project_id="test-value",
        name="test-value",
        default_title_voice_id="test-value",
        default_paragraph_voice_id="test-value",
        title="test-value",
        author="test-value",
        isbn_number="test-value",
        volume_normalization=True,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/studio/projects/test-value"
    assert captured.json_body == {
        "name": "test-value",
        "default_title_voice_id": "test-value",
        "default_paragraph_voice_id": "test-value",
        "title": "test-value",
        "author": "test-value",
        "isbn_number": "test-value",
        "volume_normalization": True,
    }
    assert result is not None


def test_delete_sends_real_wire_request(transport):
    stub = transport(200, {"status": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).studio.projects

    result = service.delete(project_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert captured.path == "/v1/studio/projects/test-value"
    assert result is not None


def test_convert_sends_real_wire_request(transport):
    stub = transport(200, {"status": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).studio.projects

    result = service.convert(project_id="test-value", regenerate_outdated=True)

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/studio/projects/test-value/convert"
    assert captured.query.get("regenerate_outdated") == ["true"]
    assert result is not None


def test_get_muted_tracks_sends_real_wire_request(transport):
    stub = transport(200, {"chapter_ids": ["test-value"]}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).studio.projects

    result = service.get_muted_tracks(project_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/studio/projects/test-value/muted-tracks"
    assert result is not None
