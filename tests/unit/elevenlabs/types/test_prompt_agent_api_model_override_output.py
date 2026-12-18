from elevenlabs.types.prompt_agent_api_model_override_output import (
    PromptAgentApiModelOverrideOutput,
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
        "prompt": "test-value",
        "llm": "gpt-4o-mini",
        "reasoning_effort": "none",
        "tool_ids": ["test-value"],
        "tool_ids_strict": True,
        "native_mcp_server_ids": ["test-value"],
        "knowledge_base": [
            {
                "type": "file",
                "name": "test-value",
                "id": "test-value",
                "usage_mode": "prompt",
            }
        ],
    }
    instance = PromptAgentApiModelOverrideOutput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
