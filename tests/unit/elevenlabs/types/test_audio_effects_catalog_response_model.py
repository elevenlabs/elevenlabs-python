from elevenlabs.types.audio_effects_catalog_response_model import (
    AudioEffectsCatalogResponseModel,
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
        "filter_presets": [
            {
                "filter_preset_id": "test-value",
                "name": "test-value",
                "description": "test-value",
            }
        ],
        "environments": [
            {
                "environment_id": "test-value",
                "name": "test-value",
                "description": "test-value",
            }
        ],
        "background_noises": [
            {
                "background_noise_id": "test-value",
                "name": "test-value",
                "description": "test-value",
            }
        ],
    }
    instance = AudioEffectsCatalogResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
