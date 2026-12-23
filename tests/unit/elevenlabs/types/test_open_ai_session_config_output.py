from elevenlabs.types.open_ai_session_config_output import OpenAiSessionConfigOutput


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
        "type": "realtime",
        "model": "eleven_realtime_v1_mini",
        "instructions": "test-value",
        "output_modalities": ["test-value"],
        "audio": {"input": {}, "output": {"voice": "test-value"}},
        "tools": [
            {
                "name": "test-value",
                "description": "test-value",
                "parameters": {"key": {}},
                "response_timeout_secs": 1,
                "type": "function",
            }
        ],
        "tool_choice": "test-value",
        "temperature": 1,
        "max_response_output_tokens": 1,
        "max_duration_seconds": 60,
        "tracing": "auto",
    }
    instance = OpenAiSessionConfigOutput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
