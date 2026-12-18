from elevenlabs.types.subagent_config_output import SubagentConfigOutput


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
        "agents": [
            {
                "execution_mode": "immediate",
                "timeout_secs": 10,
                "agent_id": "test-value",
                "branch_id": "test-value",
                "description": "test-value",
                "parameters": {
                    "description": "test-value",
                    "dynamic_variable": "test-value",
                    "constant_value": {"key": {}},
                    "is_omitted": True,
                    "required": ["test-value"],
                },
            }
        ],
        "self_subagent": {
            "execution_mode": "immediate",
            "timeout_secs": 10,
            "description": "test-value",
        },
        "pre_tool_speech": "force",
    }
    instance = SubagentConfigOutput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
