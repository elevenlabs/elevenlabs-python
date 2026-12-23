from elevenlabs.types.conversation_history_analysis_common_model import (
    ConversationHistoryAnalysisCommonModel,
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
        "evaluation_criteria_results": {
            "key": {
                "criteria_id": "test-value",
                "name": "test-value",
                "result": "success",
                "rationale": "test-value",
                "scoring_mode": "binary",
                "score": 1,
                "max_score": 1,
                "weight": 1,
            }
        },
        "data_collection_results": {
            "key": {
                "data_collection_id": "test-value",
                "name": "test-value",
                "value": {},
                "json_schema": {
                    "type": "boolean",
                    "description": "test-value",
                    "enum": ["test-value"],
                    "is_system_provided": True,
                    "dynamic_variable": "test-value",
                    "allowed_values_dynamic_variable": "test-value",
                    "is_omitted": True,
                },
                "rationale": "test-value",
            }
        },
        "evaluation_criteria_results_list": [
            {
                "criteria_id": "test-value",
                "name": "test-value",
                "result": "success",
                "rationale": "test-value",
                "scoring_mode": "binary",
                "score": 1,
                "max_score": 1,
                "weight": 1,
            }
        ],
        "data_collection_results_list": [
            {
                "data_collection_id": "test-value",
                "name": "test-value",
                "value": {},
                "json_schema": {
                    "type": "boolean",
                    "description": "test-value",
                    "enum": ["test-value"],
                    "is_system_provided": True,
                    "dynamic_variable": "test-value",
                    "allowed_values_dynamic_variable": "test-value",
                    "is_omitted": True,
                },
                "rationale": "test-value",
            }
        ],
        "call_successful": "success",
        "call_success_score": 1,
        "transcript_summary": "test-value",
        "call_summary_title": "test-value",
        "scoped": [
            {
                "scope": "conversation",
                "source_agent_id": "test-value",
                "source_branch_id": "test-value",
                "evaluation_criteria_results": {
                    "key": {
                        "criteria_id": "test-value",
                        "name": "test-value",
                        "result": "success",
                        "rationale": "test-value",
                        "score": 1,
                        "max_score": 1,
                        "weight": 1,
                    }
                },
                "data_collection_results": {
                    "key": {
                        "data_collection_id": "test-value",
                        "name": "test-value",
                        "value": {},
                        "rationale": "test-value",
                    }
                },
                "successful": "success",
                "success_score": 1,
            }
        ],
    }
    instance = ConversationHistoryAnalysisCommonModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
