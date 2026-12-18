from elevenlabs.types.list_procedures_response_model import ListProceduresResponseModel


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
        "procedures": [
            {
                "procedure_id": "test-value",
                "version_id": "test-value",
                "name": "test-value",
                "type": "free_form",
                "trigger": "test-value",
                "referenced_tool_ids": ["test-value"],
                "referenced_kb_ids": ["test-value"],
                "referenced_procedure_ids": ["test-value"],
                "referenced_dynamic_variables": ["test-value"],
                "written_dynamic_variables": ["test-value"],
                "folder_parent_id": "test-value",
                "visibility": {
                    "expression": {"type": "string_literal", "value": "test-value"}
                },
                "has_draft": True,
            }
        ]
    }
    instance = ListProceduresResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
