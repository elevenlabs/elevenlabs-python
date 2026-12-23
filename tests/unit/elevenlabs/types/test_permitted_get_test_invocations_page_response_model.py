from elevenlabs.types.permitted_get_test_invocations_page_response_model import (
    PermittedGetTestInvocationsPageResponseModel,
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
        "meta": {"total": 1, "page": 1, "page_size": 1},
        "results": [
            {
                "id": "test-value",
                "name": "test-value",
                "agent_id": "test-value",
                "branch_id": "test-value",
                "version_id": "test-value",
                "ran_against_draft": True,
                "runs_diverged_from_version": True,
                "created_at_unix_secs": 1,
                "test_run_count": 1,
                "passed_count": 1,
                "failed_count": 1,
                "pending_count": 1,
                "cancelled_count": 1,
                "title": "test-value",
                "access_info": {
                    "is_creator": True,
                    "creator_name": "test-value",
                    "creator_email": "test-value",
                    "role": "admin",
                },
                "repeat_count": 1,
                "cancelled": True,
                "credits_used": 1,
                "total_price": 1,
            }
        ],
        "next_cursor": "test-value",
        "has_more": True,
    }
    instance = PermittedGetTestInvocationsPageResponseModel.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
