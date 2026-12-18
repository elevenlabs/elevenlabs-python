from elevenlabs.types.alerting_settings_response import AlertingSettingsResponse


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
        "monitor_configs": {
            "key": {
                "enabled": True,
                "threshold": 0,
                "relative_increase_threshold": 0,
                "min_failure_count": 1,
                "min_history_bucket_count": 1,
                "min_sample_count": 1,
                "suspect_trigger_threshold": 1,
                "auto_resolve_after_inactive_minutes": 1,
            }
        },
        "auto_resolve_after_inactive_minutes": 1,
        "environments": ["test-value"],
        "notifiers": [{"webhook_id": "test-value", "type": "webhook"}],
    }
    instance = AlertingSettingsResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
