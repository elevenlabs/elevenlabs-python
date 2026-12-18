from elevenlabs.types.paginated_result_agent_merge_proposal_response import (
    PaginatedResultAgentMergeProposalResponse,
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
        "results": [
            {
                "id": "test-value",
                "agent_id": "test-value",
                "source_branch_id": "test-value",
                "target_branch_id": "test-value",
                "source_tip_version_id_at_creation": "test-value",
                "title": "test-value",
                "description": "test-value",
                "requested_reviewer_user_ids": ["test-value"],
                "reviews": [
                    {
                        "user_id": "test-value",
                        "state": "approved",
                        "submitted_at": 1,
                        "comment": "test-value",
                    }
                ],
                "comments": [
                    {
                        "id": "test-value",
                        "user_id": "test-value",
                        "body": "test-value",
                        "created_at": 1,
                    }
                ],
                "outcome": {"status": "open"},
                "created_at": 1,
                "updated_at": 1,
                "author_user_id": "test-value",
                "access_info": {
                    "is_creator": True,
                    "creator_name": "test-value",
                    "creator_email": "test-value",
                    "role": "admin",
                },
            }
        ],
        "next_cursor": "test-value",
        "has_more": True,
    }
    instance = PaginatedResultAgentMergeProposalResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
