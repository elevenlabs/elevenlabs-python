from elevenlabs.types.create_agent_conversation_request import (
    CreateAgentConversationRequest,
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
        "agent": {
            "type": "persisted",
            "agent_id": "test-value",
            "branch_id": "test-value",
            "overrides": {
                "prompt": "test-value",
                "language": "test-value",
                "tool_ids": ["test-value"],
                "native_mcp_server_ids": ["test-value"],
                "knowledge_base_ids": ["test-value"],
                "procedure_ids": ["test-value"],
                "custom_llm_extra_body": {"key": {}},
            },
        },
        "environment": "test-value",
        "user_id": "test-value",
        "dynamic_variables": {"key": {}},
    }
    instance = CreateAgentConversationRequest.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
