from elevenlabs.types.open_ai_audio_config_output import OpenAiAudioConfigOutput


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
        "input": {
            "format": {"rate": 1},
            "transcription": {"language": "test-value"},
            "turn_detection": {
                "create_response": True,
                "interrupt_response": True,
                "threshold": 1,
                "prefix_padding_ms": 1,
                "silence_duration_ms": 1,
                "turn_timeout": 1,
            },
            "pacing": "realtime",
        },
        "output": {"format": {}, "voice": "test-value"},
    }
    instance = OpenAiAudioConfigOutput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
