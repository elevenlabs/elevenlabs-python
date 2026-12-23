from elevenlabs.types.reception_knowledge_source import ReceptionKnowledgeSource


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
        "source_type": "file",
        "source_url": "test-value",
        "last_scraped_at_unix": 1,
        "original_filename": "test-value",
        "content_type": "test-value",
        "file_size_bytes": 1,
        "status": "processing",
        "error_message": "test-value",
        "failure_reason": "blocked_url",
        "crawl_entire_site": True,
        "scraped_pages_count": 1,
        "content_preview": "test-value",
        "processing_started_at_unix": 1,
        "id": "test-value",
        "created_at_unix": 1,
        "updated_at_unix": 1,
    }
    instance = ReceptionKnowledgeSource.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
