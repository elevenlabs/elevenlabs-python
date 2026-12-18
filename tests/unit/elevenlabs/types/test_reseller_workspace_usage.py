from elevenlabs.types.reseller_workspace_usage import ResellerWorkspaceUsage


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
        "channels": [{"channel": "phone", "quantity": 1}],
        "llm_tokens": [
            {"charge_type": "llm_input_tokens", "model": "gpt-4o-mini", "quantity": 1}
        ],
        "workspace_id": "test-value",
        "business_name": "test-value",
        "metadata": {"key": "test-value"},
        "phone_numbers": ["test-value"],
        "receptionists": [
            {
                "channels": [{"channel": "phone", "quantity": 1}],
                "llm_tokens": [
                    {
                        "charge_type": "llm_input_tokens",
                        "model": "gpt-4o-mini",
                        "quantity": 1,
                    }
                ],
                "agent_id": "test-value",
            }
        ],
    }
    instance = ResellerWorkspaceUsage.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
