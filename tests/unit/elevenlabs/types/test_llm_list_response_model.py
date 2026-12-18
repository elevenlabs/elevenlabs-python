from elevenlabs.types.llm_list_response_model import LlmListResponseModel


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
        "llms": [
            {
                "llm": "gpt-4o-mini",
                "is_checkpoint": True,
                "max_tokens_limit": 1,
                "max_context_limit": 1,
                "supports_image_input": True,
                "supports_document_input": True,
                "supports_parallel_tool_calls": True,
                "available_reasoning_efforts": ["none"],
                "available_service_tiers": ["standard"],
                "deprecation_info": {
                    "llm": "gpt-4o-mini",
                    "is_deprecated": True,
                    "is_in_warning_period": True,
                    "is_in_fallback_period": True,
                    "fallback_percentage": 1,
                    "provider_deprecation_date": "test-value",
                },
                "regional_processing_surcharge": {"multiplier": 1},
            }
        ],
        "default_deprecation_config": {
            "warning_start_days": 1,
            "fallback_start_days": 1,
            "fallback_complete_days": 1,
            "fallback_start_percentage": 1,
            "fallback_complete_percentage": 1,
        },
    }
    instance = LlmListResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
