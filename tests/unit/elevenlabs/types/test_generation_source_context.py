from elevenlabs.types.generation_source_context import GenerationSourceContext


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
        "source_type": "generation",
        "generation_id": "test-value",
        "prompt": "test-value",
        "model_id": "test-value",
        "model_provider": "test-value",
        "generation_session_id": "test-value",
        "session_iteration_id": "test-value",
        "model_parameters": {"key": {}},
        "extend_video": {
            "generation_id": "test-value",
            "content_asset_id": "test-value",
            "template_node_id": "test-value",
            "studio_clip": {
                "project_id": "test-value",
                "chapter_id": "test-value",
                "clip_type": "video",
                "clip_id": "test-value",
                "block_id": "test-value",
                "preview_url": "test-value",
            },
        },
    }
    instance = GenerationSourceContext.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
