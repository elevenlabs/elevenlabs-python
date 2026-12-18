from elevenlabs.types.smb_client_access_config import SmbClientAccessConfig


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
        "enable_secure_mode": True,
        "identity_verification_enabled": True,
        "identity_verification_email_enabled": True,
        "identity_verification_sms_enabled": True,
    }
    instance = SmbClientAccessConfig.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
