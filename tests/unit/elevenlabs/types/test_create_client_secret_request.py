from elevenlabs.types.create_client_secret_request import CreateClientSecretRequest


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
        "session": {
            "type": "realtime",
            "model": "eleven_realtime_v1_mini",
            "instructions": "test-value",
            "output_modalities": ["test-value"],
            "audio": {},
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
            "turn_detection": {
                "create_response": True,
                "interrupt_response": True,
                "threshold": 1,
                "prefix_padding_ms": 1,
                "silence_duration_ms": 1,
                "turn_timeout": 1,
            },
            "tracing": "auto",
            "include": ["test-value"],
            "parallel_tool_calls": True,
            "reasoning": {"key": {}},
            "truncation": "test-value",
            "prompt": {"key": {}},
        },
        "expires_after": {"anchor": "created_at", "seconds": 1},
    }
    instance = CreateClientSecretRequest.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
