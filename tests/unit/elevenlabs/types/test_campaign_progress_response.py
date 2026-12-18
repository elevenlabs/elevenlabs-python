from elevenlabs.types.campaign_progress_response import CampaignProgressResponse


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
        "leads": {
            "total": 1,
            "uncalled": 1,
            "leads_needing_attention": 1,
            "active": 1,
            "finished": 1,
            "finished_by_disposition": {"key": 1},
        },
        "conversations": {
            "scheduled": 1,
            "scheduled_by_type": {"key": 1},
            "awaiting_permission": 1,
            "in_progress": 1,
            "awaiting_analysis": 1,
        },
        "next_call_time_unix": 1,
    }
    instance = CampaignProgressResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
