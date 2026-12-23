from elevenlabs.types.rag_config_workflow_override_output import (
    RagConfigWorkflowOverrideOutput,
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
        "enabled": True,
        "embedding_model": "e5_mistral_7b_instruct",
        "max_vector_distance": 1,
        "max_documents_length": 1,
        "max_retrieved_rag_chunks_count": 1,
        "num_candidates": 1,
        "query_rewrite_prompt_override": "test-value",
        "knowledge_base_tool_info": {"enabled_strategies": ["cat"]},
        "include_source_urls": True,
    }
    instance = RagConfigWorkflowOverrideOutput.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
