from elevenlabs.types.transfer_to_agent_tool_config_output import (
    TransferToAgentToolConfigOutput,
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
        "system_tool_type": "transfer_to_agent",
        "transfers": [
            {
                "agent_id": "test-value",
                "branch_id": "test-value",
                "node_id": "test-value",
                "condition": "test-value",
                "delay_ms": 1,
                "transfer_message": "test-value",
                "enable_transferred_agent_first_message": True,
                "is_workflow_node_transfer": True,
                "preserve_client_tts_overrides": True,
                "preserve_voice_settings": True,
            }
        ],
    }
    instance = TransferToAgentToolConfigOutput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
