from elevenlabs.types.any_of_json_schema_property_input import (
    AnyOfJsonSchemaPropertyInput,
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
        "any_of": [
            {
                "property_kind": "array",
                "description": "test-value",
                "dynamic_variable": "test-value",
                "constant_value": {"key": {}},
                "is_omitted": True,
                "type": "object",
                "required": ["test-value"],
                "properties": {
                    "key": {
                        "type": "boolean",
                        "description": "test-value",
                        "enum": ["test-value"],
                        "is_system_provided": True,
                        "dynamic_variable": "test-value",
                        "allowed_values_dynamic_variable": "test-value",
                        "is_omitted": True,
                    }
                },
                "required_constraints": {},
                "additional_properties": {
                    "type": "boolean",
                    "description": "test-value",
                    "enum": ["test-value"],
                    "is_system_provided": True,
                    "dynamic_variable": "test-value",
                    "allowed_values_dynamic_variable": "test-value",
                    "is_omitted": True,
                },
            },
            {
                "property_kind": "array",
                "description": "test-value",
                "dynamic_variable": "test-value",
                "constant_value": {"key": {}},
                "is_omitted": True,
                "type": "object",
                "required": ["test-value"],
                "properties": {
                    "key": {
                        "type": "boolean",
                        "description": "test-value",
                        "enum": ["test-value"],
                        "is_system_provided": True,
                        "dynamic_variable": "test-value",
                        "allowed_values_dynamic_variable": "test-value",
                        "is_omitted": True,
                    }
                },
                "required_constraints": {},
                "additional_properties": {
                    "type": "boolean",
                    "description": "test-value",
                    "enum": ["test-value"],
                    "is_system_provided": True,
                    "dynamic_variable": "test-value",
                    "allowed_values_dynamic_variable": "test-value",
                    "is_omitted": True,
                },
            },
        ],
        "discriminator": "test-value",
        "description": "test-value",
    }
    instance = AnyOfJsonSchemaPropertyInput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
