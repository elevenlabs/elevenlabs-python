from elevenlabs.types.moderation_status_response_model import (
    ModerationStatusResponseModel,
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
    }
    instance = ModerationStatusResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
