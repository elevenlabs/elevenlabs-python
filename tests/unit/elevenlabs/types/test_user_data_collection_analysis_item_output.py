from elevenlabs.types.user_data_collection_analysis_item_output import (
    UserDataCollectionAnalysisItemOutput,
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
        "source": "user",
        "llm": "gpt-4o-mini",
        "kind": "data_collection",
        "value_schema": {
            "type": "boolean",
            "description": "test-value",
            "enum": ["test-value"],
            "is_system_provided": True,
            "dynamic_variable": "test-value",
            "allowed_values": {
                "dynamic_variable": "test-value",
                "skip_if_missing": True,
            },
            "allowed_values_dynamic_variable": "test-value",
            "constant_value": "test-value",
            "is_omitted": True,
        },
    }
    instance = UserDataCollectionAnalysisItemOutput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
