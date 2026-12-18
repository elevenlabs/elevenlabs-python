from elevenlabs.types.list_response_agent_branch_summary import (
    ListResponseAgentBranchSummary,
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
                "description": "test-value",
                "created_at": 1,
                "last_committed_at": 1,
                "is_archived": True,
                "protection_status": "writer_perms_required",
                "auto_rebase": True,
                "sync_status": {"branch_id": "test-value"},
                "access_info": {
                    "is_creator": True,
                    "creator_name": "test-value",
                    "creator_email": "test-value",
                    "role": "admin",
                },
                "current_live_percentage": 1,
                "parent_branch_id": "test-value",
                "base_branch_id": "test-value",
                "draft_exists": True,
                "draft_created_at": 1,
                "draft_is_behind_tip": True,
                "calls_7d": 1,
                "commits_ahead": 1,
                "commits_behind": 1,
                "merged_into_branch_id": "test-value",
            }
        ],
    }
    instance = ListResponseAgentBranchSummary.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
