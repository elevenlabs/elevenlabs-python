from elevenlabs.types.analysis_item_response_model import AnalysisItemResponseModel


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
        "id": "test-value",
        "definition": {
            "name": "test-value",
            "conversation_goal_prompt": "test-value",
            "use_knowledge_base": True,
            "kind": "evaluation",
        },
        "access_info": {
            "is_creator": True,
            "creator_name": "test-value",
            "creator_email": "test-value",
            "role": "admin",
            "anonymous_access_level_override": "admin",
            "access_source": "creator",
        },
        "created_at_unix_secs": 1,
        "updated_at_unix_secs": 1,
        "current_version_id": "test-value",
        "legacy_source_id": "test-value",
    }
    instance = AnalysisItemResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
