from elevenlabs.types.agent_branch_response import AgentBranchResponse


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
        "description": "test-value",
        "created_at": 1,
        "last_committed_at": 1,
        "is_archived": True,
        "protection_status": "writer_perms_required",
        "auto_rebase": True,
        "sync_status": {
            "branch_id": "test-value",
            "last_attempt": {"outcome": "succeeded", "attempted_at": 1},
        },
        "access_info": {
            "is_creator": True,
            "creator_name": "test-value",
            "creator_email": "test-value",
            "role": "admin",
            "anonymous_access_level_override": "admin",
            "access_source": "creator",
        },
        "current_live_percentage": 1,
        "parent_branch": {"id": "test-value", "name": "test-value"},
        "most_recent_versions": [
            {
                "id": "test-value",
                "agent_id": "test-value",
                "branch_id": "test-value",
                "version_description": "test-value",
                "seq_no_in_branch": 1,
                "time_committed_secs": 1,
                "parents": {
                    "in_branch_parent_id": "test-value",
                    "out_of_branch_parent_id": "test-value",
                    "merged_into_branch_id": "test-value",
                    "merged_from_branch_id": "test-value",
                    "merged_from_version_id": "test-value",
                    "rebased_from_version_id": "test-value",
                },
                "access_info": {
                    "is_creator": True,
                    "creator_name": "test-value",
                    "creator_email": "test-value",
                    "role": "admin",
                },
                "merged_authors": [
                    {
                        "is_creator": True,
                        "creator_name": "test-value",
                        "creator_email": "test-value",
                        "role": "admin",
                    }
                ],
            }
        ],
    }
    instance = AgentBranchResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
