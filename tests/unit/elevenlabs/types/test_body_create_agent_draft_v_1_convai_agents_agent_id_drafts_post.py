from elevenlabs.types.body_create_agent_draft_v_1_convai_agents_agent_id_drafts_post import (
    BodyCreateAgentDraftV1ConvaiAgentsAgentIdDraftsPost,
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
        "conversation_config": {"key": {}},
        "platform_settings": {"key": {}},
        "workflow": {
            "edges": {"key": {"source": "test-value", "target": "test-value"}},
            "nodes": {
                "key": {
                    "label": "test-value",
                    "edge_order": ["test-value"],
                    "type": "start",
                }
            },
            "prevent_subagent_loops": True,
        },
        "name": "test-value",
        "tags": ["test-value"],
    }
    instance = (
        BodyCreateAgentDraftV1ConvaiAgentsAgentIdDraftsPost.model_validate_original(
            wire
        )
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
