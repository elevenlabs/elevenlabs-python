from elevenlabs.types.tts_conversational_config_workflow_override_output import (
    TtsConversationalConfigWorkflowOverrideOutput,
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
        "model_id": "eleven_turbo_v2",
        "voice_id": "test-value",
        "supported_voices": [
            {
                "label": "test-value",
                "voice_id": "test-value",
                "description": "test-value",
                "language": "test-value",
                "model_family": "turbo",
                "optimize_streaming_latency": 0,
                "stability": 0,
                "speed": 0.7,
                "similarity_boost": 0,
                "clone_strength": 0,
                "gain_db": -12,
            }
        ],
        "expressive_mode": True,
        "suggested_audio_tags": [{"tag": "test-value", "description": "test-value"}],
        "agent_output_audio_format": "pcm_8000",
        "optimize_streaming_latency": 0,
        "stability": 1,
        "speed": 1,
        "similarity_boost": 1,
        "clone_strength": 1,
        "gain_db": 1,
        "text_normalisation_type": "system_prompt",
        "pronunciation_dictionary_locators": [
            {"pronunciation_dictionary_id": "test-value", "version_id": "test-value"}
        ],
        "enable_phoneme_tags": True,
        "audio_effects": {
            "filter_preset_id": "test-value",
            "distance": 0,
            "environment_id": "test-value",
            "background_noise_id": "test-value",
            "send_level": 0,
            "pan": -1,
        },
    }
    instance = TtsConversationalConfigWorkflowOverrideOutput.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
