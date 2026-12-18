from elevenlabs.types.batch_call_detailed_response import BatchCallDetailedResponse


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
        "phone_number_id": "test-value",
        "phone_provider": "twilio",
        "whatsapp_params": {
            "whatsapp_phone_number_id": "test-value",
            "whatsapp_call_permission_request_template_name": "test-value",
            "whatsapp_call_permission_request_template_language_code": "test-value",
        },
        "name": "test-value",
        "agent_id": "test-value",
        "branch_id": "test-value",
        "environment": "test-value",
        "created_at_unix": 1,
        "scheduled_time_unix": 1,
        "timezone": "test-value",
        "total_calls_dispatched": 1,
        "total_calls_scheduled": 1,
        "total_calls_finished": 1,
        "last_updated_at_unix": 1,
        "status": "pending",
        "retry_count": 1,
        "telephony_call_config": {
            "ringing_timeout_secs": 1,
            "twilio_call_recording_enabled": True,
            "twilio_machine_detection": {},
        },
        "target_concurrency_limit": 1,
        "agent_name": "test-value",
        "branch_name": "test-value",
        "recipients": [
            {
                "id": "test-value",
                "phone_number": "test-value",
                "whatsapp_user_id": "test-value",
                "status": "pending",
                "created_at_unix": 1,
                "updated_at_unix": 1,
                "conversation_id": "test-value",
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
        ],
    }
    instance = BatchCallDetailedResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
