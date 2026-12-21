from elevenlabs.types.get_library_voices_response import GetLibraryVoicesResponse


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
    }
    instance = GetLibraryVoicesResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
