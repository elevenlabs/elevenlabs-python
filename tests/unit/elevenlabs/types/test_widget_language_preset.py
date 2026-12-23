from elevenlabs.types.widget_language_preset import WidgetLanguagePreset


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
        "text_contents": {
            "main_label": "test-value",
            "start_call": "test-value",
            "start_chat": "test-value",
            "new_call": "test-value",
            "resume_call": "test-value",
            "end_call": "test-value",
            "end_chat": "test-value",
            "mute_microphone": "test-value",
            "change_language": "test-value",
            "collapse": "test-value",
            "expand": "test-value",
            "expand_widget": "test-value",
            "collapse_widget": "test-value",
            "dismiss": "test-value",
            "open_chat": "test-value",
            "copied": "test-value",
            "accept_terms": "test-value",
            "dismiss_terms": "test-value",
            "end_chat_confirmation_title": "test-value",
            "end_chat_confirmation_description": "test-value",
            "end_call_confirmation_title": "test-value",
            "end_call_confirmation_description": "test-value",
            "end_call_confirm": "test-value",
            "cancel_end_confirmation": "test-value",
            "listening_status": "test-value",
            "speaking_status": "test-value",
            "connecting_status": "test-value",
            "reconnecting_status": "test-value",
            "chatting_status": "test-value",
            "queue_waiting_status": "test-value",
            "queue_waiting_status_short": "test-value",
            "input_label": "test-value",
            "input_placeholder": "test-value",
            "input_placeholder_text_only": "test-value",
            "input_placeholder_new_conversation": "test-value",
            "user_ended_conversation": "test-value",
            "agent_ended_conversation": "test-value",
            "conversation_id": "test-value",
            "error_occurred": "test-value",
            "queue_timed_out": "test-value",
            "copy_id": "test-value",
            "initiate_feedback": "test-value",
            "request_follow_up_feedback": "test-value",
            "thanks_for_feedback": "test-value",
            "thanks_for_feedback_details": "test-value",
            "follow_up_feedback_placeholder": "test-value",
            "submit": "test-value",
            "go_back": "test-value",
            "send_message": "test-value",
            "text_mode": "test-value",
            "voice_mode": "test-value",
            "voice_mode_label": "test-value",
            "text_mode_label": "test-value",
            "switched_to_text_mode": "test-value",
            "switched_to_voice_mode": "test-value",
            "copy": "test-value",
            "download": "test-value",
            "wrap": "test-value",
            "agent_working": "test-value",
            "agent_done": "test-value",
            "agent_error": "test-value",
            "attach_file": "test-value",
            "remove_file": "test-value",
            "file_upload_error": "test-value",
            "file_type_unsupported": "test-value",
            "file_too_large": "test-value",
            "file_limit_reached": "test-value",
            "typing_indicator": "test-value",
            "thinking_status": "test-value",
            "rich_content_unavailable": "test-value",
            "carousel_previous": "test-value",
            "carousel_next": "test-value",
            "new_message": "test-value",
            "new_messages": "test-value",
        },
        "text_contents_translation": {
            "source": {"key": "test-value"},
            "text": {"key": "test-value"},
        },
        "terms_text": "test-value",
        "terms_html": "test-value",
        "terms_key": "test-value",
        "terms_translation": {"source_hash": "test-value", "text": "test-value"},
    }
    instance = WidgetLanguagePreset.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
