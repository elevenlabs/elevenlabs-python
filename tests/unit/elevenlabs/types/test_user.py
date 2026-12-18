from elevenlabs.types.user import User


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
        "user_id": "test-value",
        "workspace_id": "test-value",
        "subscription": {
            "tier": "test-value",
            "character_count": 1,
            "character_limit": 1,
            "max_character_limit_extension": 1,
            "max_credit_limit_extension": 1,
            "can_extend_character_limit": True,
            "allowed_to_extend_character_limit": True,
            "next_character_count_reset_unix": 1,
            "voice_slots_used": 1,
            "professional_voice_slots_used": 1,
            "professional_voice_slots_used_in_workspace": 1,
            "voice_limit": 1,
            "max_voice_add_edits": 1,
            "voice_add_edit_counter": 1,
            "professional_voice_limit": 1,
            "can_extend_voice_limit": True,
            "can_use_instant_voice_cloning": True,
            "can_use_professional_voice_cloning": True,
            "currency": "usd",
            "current_overage": {"amount": "test-value", "currency": "usd"},
            "status": "trialing",
            "billing_period": "monthly_period",
            "character_refresh_period": "monthly_period",
        },
        "is_new_user": True,
        "can_use_delayed_payment_methods": True,
        "is_onboarding_completed": True,
        "is_onboarding_checklist_completed": True,
        "show_compliance_terms": True,
        "first_name": "test-value",
        "email": "test-value",
        "picture": "test-value",
        "is_api_key_hashed": True,
        "xi_api_key_preview": "test-value",
        "referral_link_code": "test-value",
        "partnerstack_partner_default_link": "test-value",
        "created_at": 1,
        "seat_type": "workspace_admin",
    }
    instance = User.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
