from elevenlabs.types.run_agent_tests_request_model import RunAgentTestsRequestModel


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
        "name": "test-value",
        "tests": [
            {
                "test_id": "test-value",
                "workflow_node_id": "test-value",
                "root_folder_id": "test-value",
                "root_folder_name": "test-value",
            }
        ],
        "agent_config_override": {
            "conversation_config": {},
            "platform_settings": {
                "archived": True,
                "summary_language": "test-value",
                "auto_translate_transcript_to_app_language": True,
            },
            "workflow": {"prevent_subagent_loops": True},
        },
        "branch_id": "test-value",
        "repeat_count": 1,
    }
    instance = RunAgentTestsRequestModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
