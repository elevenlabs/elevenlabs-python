from elevenlabs.types.dub_request import DubRequest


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
        "file": "test-value",
        "csv_file": "test-value",
        "foreground_audio_file": "test-value",
        "background_audio_file": "test-value",
        "name": "test-value",
        "source_url": "test-value",
        "source_lang": "test-value",
        "target_lang": "test-value",
        "target_accent": "test-value",
        "num_speakers": 1,
        "watermark": True,
        "start_time": 1,
        "end_time": 1,
        "highest_resolution": True,
        "drop_background_audio": True,
        "use_profanity_filter": True,
        "dubbing_studio": True,
        "disable_voice_cloning": True,
        "mode": "automatic",
        "csv_fps": 1,
    }
    instance = DubRequest.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
