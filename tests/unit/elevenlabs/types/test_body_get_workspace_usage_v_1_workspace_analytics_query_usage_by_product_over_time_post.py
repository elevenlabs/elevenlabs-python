from elevenlabs.types.body_get_workspace_usage_v_1_workspace_analytics_query_usage_by_product_over_time_post import (
    BodyGetWorkspaceUsageV1WorkspaceAnalyticsQueryUsageByProductOverTimePost,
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
        "start_time": 1577836800000,
        "end_time": 1577836800000,
        "interval_seconds": 1,
        "group_by": ["product_type"],
        "filters": [
            {"column": "test-value", "operation": "in", "values": ["test-value"]}
        ],
        "time_zone": "test-value",
    }
    instance = BodyGetWorkspaceUsageV1WorkspaceAnalyticsQueryUsageByProductOverTimePost.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
