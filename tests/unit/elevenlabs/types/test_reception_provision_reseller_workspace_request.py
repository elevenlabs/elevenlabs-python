from elevenlabs.types.reception_provision_reseller_workspace_request import (
    ReceptionProvisionResellerWorkspaceRequest,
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
        "business_name": "test-value",
        "vertical": "salon_barbershop",
        "business_country": "test-value",
        "language": "test-value",
        "template_id": "test-value",
        "charge_customer": True,
        "subscription": {"tier_id": "test-value", "billing_period": "monthly_period"},
        "phone_number": "test-value",
        "members": [{"email": "test-value", "role": "workspace_admin"}],
        "complete_onboarding": True,
        "metadata": {"key": "test-value"},
        "idempotency_key": "test-value",
    }
    instance = ReceptionProvisionResellerWorkspaceRequest.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
