from elevenlabs.types.body_create_studio_project_v_1_studio_projects_post import (
    BodyCreateStudioProjectV1StudioProjectsPost,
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
        "name": "test-value",
        "default_title_voice_id": "test-value",
        "default_paragraph_voice_id": "test-value",
        "default_model_id": "test-value",
        "from_url": "test-value",
        "from_document": "test-value",
        "from_content_json": "test-value",
        "quality_preset": "standard",
        "title": "test-value",
        "author": "test-value",
        "description": "test-value",
        "genres": ["test-value"],
        "target_audience": "children",
        "language": "te",
        "content_type": "test-value",
        "original_publication_date": "test-value",
        "mature_content": True,
        "isbn_number": "test-value",
        "acx_volume_normalization": True,
        "volume_normalization": True,
        "pronunciation_dictionary_locators": ["test-value"],
        "callback_url": "test-value",
        "fiction": "fiction",
        "apply_text_normalization": "auto",
        "auto_convert": True,
        "auto_assign_voices": True,
        "source_type": "blank",
        "voice_settings": ["test-value"],
        "create_publishing_read": True,
    }
    instance = BodyCreateStudioProjectV1StudioProjectsPost.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
