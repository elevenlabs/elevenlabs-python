from elevenlabs.types.default_sharing_group_response_model import (
    DefaultSharingGroupResponseModel,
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
        "group": {
            "name": "test-value",
            "id": "test-value",
            "members": ["test-value"],
            "permissions": ["text_to_speech"],
            "group_usage_limit": 1,
            "group_pvc_limit": 1,
            "group_concurrency_limit": 1,
            "group_dubbing_concurrency_limit": 1,
            "group_music_concurrency_limit": 1,
            "character_count": 1,
            "is_scim_synced": True,
            "scim_group": {
                "scim_external_id": "test-value",
                "display_name": "test-value",
                "created_at_unix": 1,
                "updated_at_unix": 1,
            },
            "scim_frozen": True,
        },
        "permission_level": "admin",
    }
    instance = DefaultSharingGroupResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
