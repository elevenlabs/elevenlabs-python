from elevenlabs.types.get_knowledge_base_summary_file_response_model import (
    GetKnowledgeBaseSummaryFileResponseModel,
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
            "anonymous_access_level_override": "admin",
            "access_source": "creator",
        },
        "folder_parent_id": "test-value",
        "chunking_override": {
            "max_chunk_size": 1,
            "overlap_percentage": 1,
            "custom_separators": ["test-value"],
        },
        "folder_path": [{"id": "test-value"}],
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
        "type": "file",
        "external_sync_info": {
            "type": "google_drive",
            "source_entity_id": "test-value",
            "integration_connection_id": "test-value",
            "source_parent_entity_id": "test-value",
            "source_mime_type": "test-value",
            "source_modified_time": "test-value",
            "root_folder_id": "test-value",
        },
        "auto_sync_info": {
            "minimum_frequency_days": 1,
            "auto_remove": True,
            "consec_failures": 0,
            "next_refresh_by": 1,
        },
        "refresh_status": {
            "status": "queued",
            "enqueued_at": 1,
            "started_at": 1,
            "completed_at": 1,
            "last_synced_at": 1,
            "error_message": "test-value",
        },
        "is_frozen": True,
    }
    instance = GetKnowledgeBaseSummaryFileResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
