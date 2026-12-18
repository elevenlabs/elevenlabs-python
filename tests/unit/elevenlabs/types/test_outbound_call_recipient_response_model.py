from elevenlabs.types.outbound_call_recipient_response_model import (
    OutboundCallRecipientResponseModel,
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
        "id": "test-value",
        "phone_number": "test-value",
        "whatsapp_user_id": "test-value",
        "status": "pending",
        "created_at_unix": 1,
        "updated_at_unix": 1,
        "conversation_id": "test-value",
        "conversation_initiation_client_data": {
            "conversation_config_override": {},
            "custom_llm_extra_body": {"key": {}},
            "user_id": "test-value",
            "source_info": {"version": "test-value"},
            "branch_id": "test-value",
            "environment": "test-value",
            "starting_workflow_node_id": "test-value",
            "procedure_ids": ["test-value"],
            "start_procedure_ids": ["test-value"],
            "dynamic_variables": {"key": {}},
            "tool_mock_config": {"mocked_tool_names": ["test-value"]},
            "tool_mock_overrides": {
                "key": [{"mock_result": "test-value", "is_error": True}]
            },
        },
    }
    instance = OutboundCallRecipientResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
