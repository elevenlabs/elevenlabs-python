from elevenlabs.types.workspace_api_key_response_model import (
    WorkspaceApiKeyResponseModel,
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
        "name": "test-value",
        "hint": "test-value",
        "key_id": "test-value",
        "service_account_user_id": "test-value",
        "created_at_unix": 1,
        "is_disabled": True,
        "permissions": ["text_to_speech"],
        "disable_reason": "trial_ended",
        "character_limit": 1,
        "character_count": 1,
        "hashed_xi_api_key": "test-value",
        "allowed_ips": ["test-value"],
        "third_party_disable_allowed": True,
        "platform_limits": {
            "credits": {"limit": 1, "usage": 1},
            "pvc": {"limit": 1},
            "concurrency": {"limit": 1},
            "dubbing_concurrency": {"limit": 1},
            "music_concurrency": {"limit": 1},
        },
        "expires_at_unix": 1,
    }
    instance = WorkspaceApiKeyResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
