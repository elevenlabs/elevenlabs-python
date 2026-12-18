from elevenlabs.types.body_list_api_requests_v_1_workspace_analytics_requests_post import (
    BodyListApiRequestsV1WorkspaceAnalyticsRequestsPost,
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
        "limit": 1,
        "sort": "asc",
        "filters": [
            {"column": "test-value", "operation": "in", "values": ["test-value"]}
        ],
        "search": "test-value",
    }
    instance = (
        BodyListApiRequestsV1WorkspaceAnalyticsRequestsPost.model_validate_original(
            wire
        )
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
