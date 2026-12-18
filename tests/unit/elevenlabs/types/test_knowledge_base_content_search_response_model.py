from elevenlabs.types.knowledge_base_content_search_response_model import (
    KnowledgeBaseContentSearchResponseModel,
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
        "results": [
            {
                "document": {
                    "id": "test-value",
                    "name": "test-value",
                    "metadata": {
                        "created_at_unix_secs": 1,
                        "last_updated_at_unix_secs": 1,
                        "size_bytes": 1,
                    },
                    "supported_usages": ["prompt"],
                    "access_info": {
                        "is_creator": True,
                        "creator_name": "test-value",
                        "creator_email": "test-value",
                        "role": "admin",
                    },
                    "folder_parent_id": "test-value",
                    "dependent_agents": [
                        {
                            "referenced_resource_ids": ["test-value"],
                            "id": "test-value",
                            "name": "test-value",
                            "created_at_unix_secs": 1,
                            "access_level": "admin",
                            "type": "available",
                        }
                    ],
                    "type": "url",
                    "url": "test-value",
                },
                "search_snippet": [{"value": "test-value", "is_hit": True}],
                "score": 1,
            }
        ],
        "next_cursor": "test-value",
    }
    instance = KnowledgeBaseContentSearchResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
