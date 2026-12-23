from elevenlabs.types.permitted_workflow_say_node_model import (
    PermittedWorkflowSayNodeModel,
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
        "type": "say",
        "label": "test-value",
        "position": {"x": 1, "y": 1},
        "edge_order": ["test-value"],
        "conversation_config": {
            "asr": {"keywords": ["test-value"]},
            "turn": {
                "turn_timeout": 1,
                "initial_wait_time": 1,
                "silence_end_call_timeout": 1,
                "speculative_turn": True,
                "retranscribe_on_turn_timeout": True,
                "interruption_ignore_terms": ["test-value"],
                "interruption_ignore_term_languages": ["test-value"],
                "merge_with_default_ignore_terms": True,
                "transcribe_on_disabled_interruptions": True,
                "noisy_environment_message": "test-value",
            },
            "tts": {},
            "conversation": {
                "text_only": True,
                "max_duration_seconds": 1,
                "monitoring_enabled": True,
                "source_attribution": True,
            },
            "language_presets": {"key": {"overrides": {}}},
            "vad": {},
            "agent": {},
        },
        "additional_prompt": "test-value",
        "additional_knowledge_base": [
            {"type": "file", "name": "test-value", "id": "test-value"}
        ],
        "additional_tool_ids": ["test-value"],
        "message": {
            "type": "literal",
            "text": "test-value",
            "text_translations": {"key": {"value": "test-value"}},
        },
        "wait_for_speech_completion": True,
        "wait_for_user_response": True,
    }
    instance = PermittedWorkflowSayNodeModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
