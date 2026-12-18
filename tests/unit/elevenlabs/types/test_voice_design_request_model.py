from elevenlabs.types.voice_design_request_model import VoiceDesignRequestModel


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
        "voice_description": "test-valuexxxxxxxxxx",
        "model_id": "eleven_multilingual_ttv_v2",
        "text": "test-valuexxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
        "auto_generate_text": True,
        "loudness": -1,
        "seed": 0,
        "guidance_scale": 0,
        "stream_previews": True,
        "should_enhance": True,
        "remixing_session_id": "test-value",
        "remixing_session_iteration_id": "test-value",
        "quality": -1,
        "reference_audio_base64": "test-value",
        "prompt_strength": 0,
    }
    instance = VoiceDesignRequestModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
