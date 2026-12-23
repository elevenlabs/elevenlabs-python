from elevenlabs.types.base_turn_config import BaseTurnConfig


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
        "turn_timeout": 1,
        "initial_wait_time": 1,
        "silence_end_call_timeout": 1,
        "turn_eagerness": "patient",
        "spelling_patience": "auto",
        "speculative_turn": True,
        "retranscribe_on_turn_timeout": True,
        "turn_model": "turn_v2",
        "interruption_ignore_terms": ["test-value"],
        "interruption_ignore_term_languages": ["test-value"],
        "merge_with_default_ignore_terms": True,
        "transcribe_on_disabled_interruptions": True,
    }
    instance = BaseTurnConfig.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
