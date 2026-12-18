from elevenlabs.types.read_metadata_chapter_db_model import ReadMetadataChapterDbModel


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
        "chapter_name": "test-value",
        "word_count": 1,
        "char_count": 1,
        "starting_char_offset": 1,
        "has_parsed_html": True,
        "has_summary": True,
        "duration_seconds": 1,
        "file_number": "test-value",
        "is_fallback_name": True,
        "chapter_id": "test-value",
    }
    instance = ReadMetadataChapterDbModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
