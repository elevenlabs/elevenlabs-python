from elevenlabs.types.body_send_an_outbound_message_via_whats_app_v_1_convai_whatsapp_outbound_message_post import (
    BodySendAnOutboundMessageViaWhatsAppV1ConvaiWhatsappOutboundMessagePost,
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
        "whatsapp_phone_number_id": "test-value",
        "whatsapp_user_id": "test-value",
        "template_name": "test-value",
        "template_language_code": "test-value",
        "template_params": [
            {
                "parameters": [
                    {
                        "parameter_name": "test-value",
                        "text": "test-value",
                        "type": "text",
                    }
                ],
                "type": "header",
            }
        ],
        "agent_id": "test-value",
        "conversation_initiation_client_data": {
            "conversation_config_override": {},
            "custom_llm_extra_body": {"key": {}},
            "user_id": "test-value",
            "source_info": {"version": "test-value"},
            "branch_id": "test-value",
            "environment": "test-value",
            "starting_workflow_node_id": "test-value",
            "procedure_ids": ["test-value"],
            "start_procedure_ids": ["test-value"],
            "dynamic_variables": {"key": {}},
        },
    }
    instance = BodySendAnOutboundMessageViaWhatsAppV1ConvaiWhatsappOutboundMessagePost.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
