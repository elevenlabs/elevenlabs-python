from elevenlabs.types.body_submit_a_batch_call_request_v_1_convai_batch_calling_submit_post import (
    BodySubmitABatchCallRequestV1ConvaiBatchCallingSubmitPost,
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
        "call_name": "test-value",
        "agent_id": "test-value",
        "recipients": [
            {
                "id": "test-value",
                "phone_number": "test-value",
                "whatsapp_user_id": "test-value",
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
        "scheduled_time_unix": 1,
        "agent_phone_number_id": "test-value",
        "whatsapp_params": {
            "whatsapp_phone_number_id": "test-value",
            "whatsapp_call_permission_request_template_name": "test-value",
            "whatsapp_call_permission_request_template_language_code": "test-value",
        },
        "timezone": "test-value",
        "branch_id": "test-value",
        "environment": "test-value",
        "telephony_call_config": {
            "ringing_timeout_secs": 1,
            "twilio_call_recording_enabled": True,
            "twilio_machine_detection": {},
        },
        "target_concurrency_limit": 1,
    }
    instance = BodySubmitABatchCallRequestV1ConvaiBatchCallingSubmitPost.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
