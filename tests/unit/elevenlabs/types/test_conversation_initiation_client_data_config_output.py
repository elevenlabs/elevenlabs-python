from elevenlabs.types.conversation_initiation_client_data_config_output import (
    ConversationInitiationClientDataConfigOutput,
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
        "conversation_config_override": {
            "asr": {"keywords": True},
            "turn": {"noisy_environment_message": True},
            "tts": {
                "model_id": True,
                "voice_id": True,
                "supported_voices": True,
                "stability": True,
                "speed": True,
                "similarity_boost": True,
                "clone_strength": True,
                "gain_db": True,
                "pronunciation_dictionary_locators": True,
            },
            "conversation": {"text_only": True, "max_duration_seconds": True},
            "agent": {
                "first_message": True,
                "language": True,
                "max_conversation_duration_message": True,
            },
        },
        "custom_llm_extra_body": True,
        "enable_conversation_initiation_client_data_from_webhook": True,
        "enable_starting_workflow_node_id_from_client": True,
        "enable_procedure_ids_from_client": True,
    }
    instance = ConversationInitiationClientDataConfigOutput.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
