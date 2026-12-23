from elevenlabs.types.add_leads_request import AddLeadsRequest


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
        "recipients": [
            {
                "phone_number": "test-value",
                "phone_numbers": ["test-value"],
                "whatsapp_user_id": "test-value",
                "id": "test-value",
                "timezone_override": "test-value",
                "conversation_initiation_client_data": {
                    "custom_llm_extra_body": {"key": {}},
                    "user_id": "test-value",
                    "branch_id": "test-value",
                    "environment": "test-value",
                    "starting_workflow_node_id": "test-value",
                    "procedure_ids": ["test-value"],
                    "start_procedure_ids": ["test-value"],
                    "dynamic_variables": {"key": {}},
                },
            }
        ]
    }
    instance = AddLeadsRequest.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
