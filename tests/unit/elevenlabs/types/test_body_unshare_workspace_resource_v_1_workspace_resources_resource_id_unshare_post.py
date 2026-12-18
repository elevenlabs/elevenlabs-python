from elevenlabs.types.body_unshare_workspace_resource_v_1_workspace_resources_resource_id_unshare_post import (
    BodyUnshareWorkspaceResourceV1WorkspaceResourcesResourceIdUnsharePost,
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
        "resource_type": "voice",
        "user_email": "test-value",
        "group_id": "test-value",
        "workspace_api_key_id": "test-value",
    }
    instance = BodyUnshareWorkspaceResourceV1WorkspaceResourcesResourceIdUnsharePost.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
