from elevenlabs.types.chapter_with_content_response_model import (
    ChapterWithContentResponseModel,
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
        "chapter_id": "test-value",
        "name": "test-value",
        "last_conversion_date_unix": 1,
        "conversion_progress": 1,
        "can_be_downloaded": True,
        "state": "default",
        "has_video": True,
        "has_visual_content": True,
        "voice_ids": ["test-value"],
        "statistics": {
            "characters_unconverted": 1,
            "characters_converted": 1,
            "paragraphs_converted": 1,
            "paragraphs_unconverted": 1,
            "credits_needed_to_convert": 1,
            "voice_statistics": [
                {
                    "project_voice_ref_id": "test-value",
                    "characters_unconverted": 1,
                    "characters_converted": 1,
                    "credits_needed_to_convert": 1,
                    "voice_id": "test-value",
                }
            ],
        },
        "last_conversion_error": "test-value",
        "content": {
            "blocks": [
                {
                    "block_id": "test-value",
                    "nodes": [
                        {
                            "type": "tts_node",
                            "project_voice_ref_id": "test-value",
                            "text": "test-value",
                            "voice_id": "test-value",
                        }
                    ],
                }
            ]
        },
    }
    instance = ChapterWithContentResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
