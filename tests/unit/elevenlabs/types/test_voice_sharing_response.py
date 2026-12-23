from elevenlabs.types.voice_sharing_response import VoiceSharingResponse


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
    }
    instance = VoiceSharingResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
