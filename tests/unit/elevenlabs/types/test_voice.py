from elevenlabs.types.voice import Voice


def _decode_bytes(value):
    """
    Recursively decodes `bytes` back to `str`, so a binary field's round-trip compares equal to
    the wire-shaped `str` it was validated from: pydantic coerces a `str` input into `bytes` for a
    `bytes`-typed field, and `model_dump_original` returns it as `bytes`, not the original `str`.
    """
    if isinstance(value, bytes):
        return value.decode("utf-8")
    if isinstance(value, dict):
        return {key: _decode_bytes(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_decode_bytes(item) for item in value]
    return value


def test_fully_populated_round_trip():
    wire = {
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
    }
    instance = Voice.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
