from __future__ import annotations
import typing
from typing import Any

WebhookTypes = typing.Union[
    typing.Literal[
        "project_conversion_status",
        "chapter_conversion_status",
        "post_call_transcription",
        "post_call_transcription_otel",
        "post_call_audio",
        "post_call_unredacted_transcription",
        "post_call_unredacted_transcription_otel",
        "post_call_unredacted_audio",
        "post_call_analysis",
        "call_initiation_failure",
        "conversation_initiation_client_data",
        "answering_machine_detection",
        "voice_removal_notice",
        "voice_removal_notice_withdrawn",
        "voice_removed",
        "speech_to_text_transcription",
        "webhook_error",
        "speech_to_text_batch",
        "agent_qa_evaluation_completed",
        "convai_alerting_notification",
        "flows_generation",
        "flows_template_run",
        "dubbing_project_ready",
        "dubbing_project_failed",
        "dubbing_language_completed",
        "dubbing_language_failed",
        "support_ticket_message_added",
    ],
    typing.Any,
]
