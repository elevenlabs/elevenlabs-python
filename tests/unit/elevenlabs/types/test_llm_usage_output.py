from elevenlabs.types.llm_usage_output import LlmUsageOutput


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
        "model_usage": {
            "key": {
                "input": {"tokens": 1, "price": 1},
                "input_cache_read": {"tokens": 1, "price": 1},
                "input_cache_write": {"tokens": 1, "price": 1},
                "output_total": {"tokens": 1, "price": 1},
                "output_total_reasoning_portion": {"tokens": 1, "price": 1},
            }
        }
    }
    instance = LlmUsageOutput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
