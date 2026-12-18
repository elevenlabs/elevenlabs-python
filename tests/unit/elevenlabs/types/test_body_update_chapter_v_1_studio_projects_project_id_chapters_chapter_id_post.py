from elevenlabs.types.body_update_chapter_v_1_studio_projects_project_id_chapters_chapter_id_post import (
    BodyUpdateChapterV1StudioProjectsProjectIdChaptersChapterIdPost,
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
        "content": {
            "blocks": [
                {
                    "nodes": [
                        {
                            "type": "tts_node",
                            "text": "test-value",
                            "voice_id": "test-value",
                        }
                    ],
                    "block_id": "test-value",
                }
            ]
        },
    }
    instance = BodyUpdateChapterV1StudioProjectsProjectIdChaptersChapterIdPost.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
