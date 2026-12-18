from elevenlabs.types.body_create_a_merge_proposal_v_1_convai_agents_agent_id_merge_proposals_post import (
    BodyCreateAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsPost,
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
        "source_branch_id": "test-value",
        "target_branch_id": "test-value",
        "title": "test-value",
        "description": "test-value",
        "requested_reviewer_user_ids": ["test-value"],
        "issue_id": "test-value",
        "triage_ticket_id": "test-value",
    }
    instance = BodyCreateAMergeProposalV1ConvaiAgentsAgentIdMergeProposalsPost.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
