from elevenlabs.types.permitted_get_test_suite_invocation_response_model import (
    PermittedGetTestSuiteInvocationResponseModel,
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
        "name": "test-value",
        "agent_id": "test-value",
        "branch_id": "test-value",
        "version_id": "test-value",
        "ran_against_draft": True,
        "created_at": 1,
        "folder_id": "test-value",
        "repeat_count": 1,
        "cancelled": True,
        "bucketing_status": "pending",
        "result_groups": [
            {
                "test_id": "test-value",
                "test_name": "test-value",
                "workflow_node_id": "test-value",
                "buckets": [
                    {
                        "test_run_ids": ["test-value"],
                        "title": "test-value",
                        "reason": "test-value",
                        "status": "pending",
                    }
                ],
            }
        ],
        "test_runs": [
            {
                "test_run_id": "test-value",
                "test_info": {
                    "dynamic_variables": {"key": {}},
                    "environment": "test-value",
                    "success_condition": "test-value",
                    "type": "llm",
                },
                "test_invocation_id": "test-value",
                "agent_id": "test-value",
                "branch_id": "test-value",
                "version_id": "test-value",
                "ran_against_draft": True,
                "workflow_node_id": "test-value",
                "status": "pending",
                "agent_responses": [
                    {
                        "role": "user",
                        "message": "test-value",
                        "llm_override": "test-value",
                        "producing_llm": "test-value",
                        "time_in_call_secs": 1,
                        "interrupted": True,
                        "ignored_as_backchannel": True,
                        "original_message": "test-value",
                        "source_event_id": 1,
                        "used_static_kb_document_ids": ["test-value"],
                        "user_identifier": "test-value",
                        "id": "test-value",
                        "created_at_unix_ms": 1,
                    }
                ],
                "triggered_guardrails": [
                    {"guardrail_type": "custom", "guardrail_name": "test-value"}
                ],
                "test_id": "test-value",
                "test_name": "test-value",
                "condition_result": {"result": "success"},
                "last_updated_at_unix": 1,
                "metadata": {
                    "workspace_id": "test-value",
                    "test_name": "test-value",
                    "ran_by_user_email": "test-value",
                },
                "root_folder_id": "test-value",
                "root_folder_name": "test-value",
                "environment": "test-value",
                "credits_used": 1,
                "charging": {
                    "dev_discount": True,
                    "is_burst": True,
                    "tier": "test-value",
                    "llm_price": 1,
                    "llm_charge": 1,
                    "call_charge": 1,
                    "platform_charge": 1,
                    "platform_price": 1,
                    "free_minutes_consumed": 1,
                    "free_llm_dollars_consumed": 1,
                    "voice_surcharge_charge": 1,
                },
            }
        ],
    }
    instance = PermittedGetTestSuiteInvocationResponseModel.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
