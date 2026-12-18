from elevenlabs.types.subscription_extras_response_model import (
    SubscriptionExtrasResponseModel,
)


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
        "concurrency": 1,
        "convai_concurrency": 1,
        "enterprise_music_concurrency": 1,
        "music_finetunes_total_limit": 1,
        "music_finetunes_monthly_limit": 1,
        "music_finetunes_concurrency_limit": 1,
        "convai_chars_per_minute": 1,
        "convai_asr_chars_per_minute": 1,
        "force_logging_disabled": True,
        "can_request_manual_pro_voice_verification": True,
        "can_bypass_voice_captcha": True,
        "moderation": {
            "is_in_probation": True,
            "enterprise_check_nogo_voice": True,
            "enterprise_check_block_nogo_voice": True,
            "never_live_moderate": True,
            "nogo_voice_similar_voice_upload_count": 1,
            "enterprise_background_moderation_enabled": True,
            "is_ivc_captcha_required": True,
            "safety_status": "appeal_approved",
            "warning_status": "warning",
            "on_watchlist": True,
        },
        "unused_characters_rolled_over_from_previous_period": 1,
        "overused_characters_rolled_over_from_previous_period": 1,
        "usage": {
            "rollover_credits_quota": 1,
            "subscription_cycle_credits_quota": 1,
            "manually_gifted_credits_quota": 1,
            "payg_credits_quota": 1,
            "rollover_credits_used": 1,
            "subscription_cycle_credits_used": 1,
            "manually_gifted_credits_used": 1,
            "payg_credits_used": 1,
            "paid_usage_based_credits_used": 1,
            "actual_reported_credits": 1,
        },
    }
    instance = SubscriptionExtrasResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
