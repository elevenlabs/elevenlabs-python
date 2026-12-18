from elevenlabs.types.body_edit_service_account_api_key_v_1_service_accounts_service_account_user_id_api_keys_api_key_id_patch import (
    BodyEditServiceAccountApiKeyV1ServiceAccountsServiceAccountUserIdApiKeysApiKeyIdPatch,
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
        "is_enabled": True,
        "name": "test-value",
        "permissions": ["text_to_speech"],
        "character_limit": 1,
        "allowed_ips": ["test-value"],
        "third_party_disable_allowed": True,
        "tts_concurrency_limit": 1,
        "dubbing_concurrency_limit": 1,
        "music_concurrency_limit": 1,
        "expires_at_unix": 1,
    }
    instance = BodyEditServiceAccountApiKeyV1ServiceAccountsServiceAccountUserIdApiKeysApiKeyIdPatch.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
