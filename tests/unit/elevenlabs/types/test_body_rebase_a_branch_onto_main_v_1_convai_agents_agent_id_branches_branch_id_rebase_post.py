from elevenlabs.types.body_rebase_a_branch_onto_main_v_1_convai_agents_agent_id_branches_branch_id_rebase_post import (
    BodyRebaseABranchOntoMainV1ConvaiAgentsAgentIdBranchesBranchIdRebasePost,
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
        "conflict_resolutions": [
            {
                "conflict_id": "test-value",
                "choice": "source",
                "custom_value": "test-value",
            }
        ],
        "branch_tip_id": "test-value",
        "source_tip_id": "test-value",
    }
    instance = BodyRebaseABranchOntoMainV1ConvaiAgentsAgentIdBranchesBranchIdRebasePost.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
