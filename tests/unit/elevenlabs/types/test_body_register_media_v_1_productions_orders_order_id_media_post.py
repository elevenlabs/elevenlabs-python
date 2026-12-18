from elevenlabs.types.body_register_media_v_1_productions_orders_order_id_media_post import (
    BodyRegisterMediaV1ProductionsOrdersOrderIdMediaPost,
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
        "declared_language": "test-value",
        "media": "test-value",
        "media_url": "test-value",
        "media_url_filename": "test-value",
        "media_url_content_type": "test-value",
    }
    instance = (
        BodyRegisterMediaV1ProductionsOrdersOrderIdMediaPost.model_validate_original(
            wire
        )
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
