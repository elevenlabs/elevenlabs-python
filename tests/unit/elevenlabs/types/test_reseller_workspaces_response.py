from elevenlabs.types.reseller_workspaces_response import ResellerWorkspacesResponse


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
        "workspaces": [
            {
                "workspace_id": "test-value",
                "business_name": "test-value",
                "metadata": {"key": "test-value"},
                "billing_tier": "test-value",
                "receptionist_count": 1,
                "calls_last_30_days": 1,
                "created_at_unix": 1,
                "subscription": {
                    "tier_id": "test-value",
                    "subscription_price_usd": 1,
                    "billing_period": "monthly_period",
                    "billing_period_end_unix": 1,
                    "cancel_at_unix": 1,
                    "pending_downgrade_tier": "test-value",
                    "pending_downgrade_at_unix": 1,
                },
                "charge_customer": True,
                "can_delete": True,
                "has_payment_issue": True,
                "owner_email": "test-value",
                "onboarding_completed_at_unix": 1,
            }
        ],
        "total": 1,
        "next_cursor": "test-value",
        "has_more": True,
    }
    instance = ResellerWorkspacesResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
