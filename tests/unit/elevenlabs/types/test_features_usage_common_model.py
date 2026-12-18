from elevenlabs.types.features_usage_common_model import FeaturesUsageCommonModel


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
        "language_detection": {"enabled": True, "used": True},
        "transfer_to_agent": {"enabled": True, "used": True},
        "transfer_to_number": {"enabled": True, "used": True},
        "multivoice": {"enabled": True, "used": True},
        "dtmf_tones": {"enabled": True, "used": True},
        "external_mcp_servers": {"enabled": True, "used": True},
        "pii_zrm_workspace": True,
        "pii_zrm_agent": True,
        "tool_dynamic_variable_updates": {"enabled": True, "used": True},
        "is_livekit": True,
        "voicemail_detection": {"enabled": True, "used": True},
        "dtmf_input": {"enabled": True, "used": True},
        "workflow": {
            "enabled": True,
            "tool_node": {"enabled": True, "used": True},
            "standalone_agent_node": {"enabled": True, "used": True},
            "phone_number_node": {"enabled": True, "used": True},
            "end_node": {"enabled": True, "used": True},
            "override_agent_node": {"enabled": True, "used": True},
        },
        "agent_testing": {
            "enabled": True,
            "tests_ran_after_last_modification": True,
            "tests_ran_in_last_7_days": True,
        },
        "versioning": {"enabled": True, "used": True},
        "file_input": {"enabled": True, "used": True},
        "freeform_procedure": {"enabled": True, "used": True},
        "structured_procedure": {"enabled": True, "used": True},
    }
    instance = FeaturesUsageCommonModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
