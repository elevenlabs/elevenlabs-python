from elevenlabs.types.body_merge_a_branch_into_a_target_branch_v_1_convai_agents_agent_id_branches_source_branch_id_merge_post import (
    BodyMergeABranchIntoATargetBranchV1ConvaiAgentsAgentIdBranchesSourceBranchIdMergePost,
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
        "archive_source_branch": True,
        "force": True,
        "conflict_resolutions": [
            {
                "conflict_id": "test-value",
                "choice": "source",
                "custom_value": "test-value",
            }
        ],
        "source_tip_id": "test-value",
        "target_tip_id": "test-value",
    }
    instance = BodyMergeABranchIntoATargetBranchV1ConvaiAgentsAgentIdBranchesSourceBranchIdMergePost.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
