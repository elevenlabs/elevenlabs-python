from elevenlabs.types.body_compute_rag_indexes_in_batch_v_1_convai_knowledge_base_rag_index_post import (
    BodyComputeRagIndexesInBatchV1ConvaiKnowledgeBaseRagIndexPost,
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
        "items": [
            {
                "document_id": "test-value",
                "create_if_missing": True,
                "model": "e5_mistral_7b_instruct",
            }
        ]
    }
    instance = BodyComputeRagIndexesInBatchV1ConvaiKnowledgeBaseRagIndexPost.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
