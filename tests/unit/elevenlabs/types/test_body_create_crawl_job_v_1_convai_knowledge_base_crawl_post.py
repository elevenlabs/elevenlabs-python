from elevenlabs.types.body_create_crawl_job_v_1_convai_knowledge_base_crawl_post import (
    BodyCreateCrawlJobV1ConvaiKnowledgeBaseCrawlPost,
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
        "url": "test-value",
        "max_depth": 1,
        "max_pages": 1,
        "pattern": "test-value",
        "exclude_patterns": ["test-value"],
        "sitemap_urls": ["test-value"],
        "parent_folder_id": "test-value",
        "enable_auto_sync": True,
        "auto_remove": True,
        "auto_discover": True,
        "minimum_frequency_days": 1,
    }
    instance = BodyCreateCrawlJobV1ConvaiKnowledgeBaseCrawlPost.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
