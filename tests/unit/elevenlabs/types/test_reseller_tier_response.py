from elevenlabs.types.reseller_tier_response import ResellerTierResponse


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
        "tier_id": "test-value",
        "display_name": "test-value",
        "currency": "USD",
        "tier_economics": {
            "monthly_price_usd": 1,
            "annual_price_usd": 1,
            "included_minutes_per_month": 1,
            "channel_pools": [
                {
                    "channels": ["phone"],
                    "included_units": 0,
                    "overage_price_per_unit_usd": 0,
                }
            ],
            "overage_price_per_minute_usd": 1,
            "max_phone_numbers": 1,
            "concurrent_calls": 1,
            "max_active_locations": 1,
            "max_customer_facing_agents": 1,
            "max_team_members": 1,
            "assistant_daily_messages": 1,
        },
    }
    instance = ResellerTierResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
