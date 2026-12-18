from elevenlabs.types.reception_reseller_workspaces_billing_periods_response import (
    ReceptionResellerWorkspacesBillingPeriodsResponse,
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
        "workspaces": [
            {
                "workspace_id": "test-value",
                "business_name": "test-value",
                "metadata": {"key": "test-value"},
                "periods": [
                    {
                        "billing_cycle_id": "test-value",
                        "billing_period": "monthly_period",
                        "start_unix": 1,
                        "end_unix": 1,
                        "closed_by": "new_subscription",
                        "tier": {
                            "tier_id": "test-value",
                            "tier_name": "test-value",
                            "credits": 1,
                            "channel_pools": [
                                {"channels": ["phone"], "included_units": 1}
                            ],
                        },
                        "counters": {
                            "credits_used": 1,
                            "overage_credits": 1,
                            "channel_pools": [{"channels": ["phone"], "units_used": 1}],
                        },
                    }
                ],
            }
        ],
        "next_cursor": "test-value",
        "has_more": True,
    }
    instance = (
        ReceptionResellerWorkspacesBillingPeriodsResponse.model_validate_original(wire)
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
