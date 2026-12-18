from elevenlabs.types.conversation_config_workflow_override_output import (
    ConversationConfigWorkflowOverrideOutput,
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
        "text_only": True,
        "max_duration_seconds": 1,
        "client_events": ["conversation_initiation_metadata"],
        "file_input": {
            "enabled": True,
            "max_files_in_memory": 1,
            "max_files_per_conversation": 1,
        },
        "monitoring_enabled": True,
        "monitoring_events": ["conversation_initiation_metadata"],
        "dtmf_input_settings": {
            "dtmf_input_timeout": 0.5,
            "hash_terminator": True,
            "redact_input": True,
        },
        "background_sound": {
            "source_type": "preset",
            "source_id": "office2",
            "volume": 1,
            "crossfade_loop": True,
        },
        "source_attribution": True,
    }
    instance = ConversationConfigWorkflowOverrideOutput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
