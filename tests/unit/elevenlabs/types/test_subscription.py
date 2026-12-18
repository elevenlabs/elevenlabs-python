from elevenlabs.types.subscription import Subscription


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
        "next_invoice": {
            "amount_due_cents": 1,
            "subtotal_cents": 1,
            "tax_cents": 1,
            "discount_percent_off": 1,
            "discount_amount_off": 1,
            "discounts": [{"discount_percent_off": 1, "discount_amount_off": 1}],
            "next_payment_attempt_unix": 1,
            "payment_intent_status": "canceled",
            "payment_intent_statusses": ["canceled"],
        },
        "open_invoices": [
            {
                "amount_due_cents": 1,
                "subtotal_cents": 1,
                "tax_cents": 1,
                "discount_percent_off": 1,
                "discount_amount_off": 1,
                "discounts": [{"discount_percent_off": 1, "discount_amount_off": 1}],
                "next_payment_attempt_unix": 1,
                "payment_intent_status": "canceled",
                "payment_intent_statusses": ["canceled"],
            }
        ],
        "has_open_invoices": True,
        "cancels_immediately": True,
        "pending_change": {
            "next_tier": "free",
            "next_billing_period": "monthly_period",
            "timestamp_seconds": 1,
            "kind": "change",
        },
        "has_used_starter_coupon_on_account": True,
        "has_used_creator_coupon_on_account": True,
        "is_eligible_for_starter_promo": True,
    }
    instance = Subscription.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
