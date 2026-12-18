from elevenlabs.types.webhook_tool_api_schema_config_input import (
    WebhookToolApiSchemaConfigInput,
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
        "request_headers": {"key": "test-value"},
        "url": "test-value",
        "method": "GET",
        "path_params_schema": {
            "key": {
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
            }
        },
        "query_params_schema": {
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
            "required": ["test-value"],
        },
        "request_body_schema": {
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
        "response_body_schema": {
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
        "response_filter": {
            "mode": "all",
            "filters": ["test-value"],
            "content_type": "application/json",
        },
        "content_type": "application/json",
        "auth_resolved_params": ["test-value"],
        "auth_connection": {"auth_connection_id": "test-value"},
    }
    instance = WebhookToolApiSchemaConfigInput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
