from elevenlabs.types.privacy_config_output import PrivacyConfigOutput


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
        "record_voice": True,
        "retention_days": 1,
        "delete_transcript_and_pii": True,
        "delete_audio": True,
        "apply_to_existing_conversations": True,
        "zero_retention_mode": True,
        "conversation_history_redaction": {
            "enabled": True,
            "entities": ["name"],
            "excluded_data_collection_ids": ["test-value"],
        },
        "user_memory": {
            "enabled": True,
            "scale": "minimal",
            "identity_policy": {"rules": [{"verification_method": "unverified"}]},
        },
    }
    instance = PrivacyConfigOutput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
