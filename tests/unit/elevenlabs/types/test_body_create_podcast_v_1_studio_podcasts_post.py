from elevenlabs.types.body_create_podcast_v_1_studio_podcasts_post import (
    BodyCreatePodcastV1StudioPodcastsPost,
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
        "model_id": "test-value",
        "mode": {
            "type": "conversation",
            "conversation": {
                "host_voice_id": "test-value",
                "guest_voice_id": "test-value",
            },
        },
        "source": {"type": "text", "text": "test-value"},
        "quality_preset": "standard",
        "duration_scale": "short",
        "language": "te",
        "intro": "test-value",
        "outro": "test-value",
        "instructions_prompt": "test-value",
        "highlights": ["test-value"],
        "callback_url": "test-value",
        "apply_text_normalization": "auto",
    }
    instance = BodyCreatePodcastV1StudioPodcastsPost.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
