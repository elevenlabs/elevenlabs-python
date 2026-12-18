from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .webhook_event_type import WebhookEventType
from .webhook_transcript_format import WebhookTranscriptFormat


class ConvAiWebhooks(BaseModel):
    """ConvAiWebhooks

    :param post_call_webhook_id: post_call_webhook_id, defaults to None
    :type post_call_webhook_id: str, optional
    :param events: List of event types to send via webhook. Options: transcript, audio, call_initiation_failure, answering_machine_detection, unredacted_transcript, unredacted_audio., defaults to None
    :type events: List[WebhookEventType], optional
    :param transcript_format: transcript_format, defaults to None
    :type transcript_format: WebhookTranscriptFormat, optional
    :param include_envelope: When the transcript format is OpenTelemetry, send the webhook envelope around the OTLP export. Set false to POST the export itself. Stored as true for every other transcript format., defaults to None
    :type include_envelope: bool, optional
    :param exclude_transcript: When true, JSON post-call transcription webhooks omit the turn-by-turn transcript. Analysis, metadata, and other conversation fields are still sent. Ignored for OpenTelemetry transcript format., defaults to None
    :type exclude_transcript: bool, optional
    :param lite_payload: When true, JSON post-call transcription and analysis webhooks send a smaller payload with the same structure. It leaves out: - null, `{}` and `[]` fields, and `false` booleans in transcript turns (a missing boolean means `false`); - fields that repeat another one, such as the `analysis` `*_list` copies (the keyed results and `scoped` stay), `detailed_model_usage`, `system__conversation_history`, the `system__time` variables, and a tool result's parsed `result`; - `metadata.features_usage` and each data collection item's `json_schema.description`. Combines with `exclude_transcript`. Ignored for the OpenTelemetry format., defaults to None
    :type lite_payload: bool, optional
    :param audio_as_url: When true, post-call audio webhooks carry a download link to the stored recording (`audio_url`, valid for 24 hours) instead of the base64 MP3 (`full_audio`). Cannot be enabled in zero retention mode or with conversation encryption. The MP3 is still sent when the recording is not stored, and for unredacted audio., defaults to None
    :type audio_as_url: bool, optional
    :param send_audio: DEPRECATED: Use 'events' field instead. Whether to send audio data with post-call webhooks for ConvAI conversations, defaults to None
    :type send_audio: bool, optional
    """

    post_call_webhook_id: Optional[str] = Field(default=None)
    events: Optional[List[WebhookEventType]] = Field(
        default=None,
        description="List of event types to send via webhook. Options: transcript, audio, call_initiation_failure, answering_machine_detection, unredacted_transcript, unredacted_audio.",
    )
    transcript_format: Optional[WebhookTranscriptFormat] = Field(default=None)
    include_envelope: Optional[bool] = Field(
        default=None,
        description="When the transcript format is OpenTelemetry, send the webhook envelope around the OTLP export. Set false to POST the export itself. Stored as true for every other transcript format.",
    )
    exclude_transcript: Optional[bool] = Field(
        default=None,
        description="When true, JSON post-call transcription webhooks omit the turn-by-turn transcript. Analysis, metadata, and other conversation fields are still sent. Ignored for OpenTelemetry transcript format.",
    )
    lite_payload: Optional[bool] = Field(
        default=None,
        description="When true, JSON post-call transcription and analysis webhooks send a smaller payload with the same structure. It leaves out: - null, `{}` and `[]` fields, and `false` booleans in transcript turns (a missing boolean means `false`); - fields that repeat another one, such as the `analysis` `*_list` copies (the keyed results and `scoped` stay), `detailed_model_usage`, `system__conversation_history`, the `system__time` variables, and a tool result's parsed `result`; - `metadata.features_usage` and each data collection item's `json_schema.description`. Combines with `exclude_transcript`. Ignored for the OpenTelemetry format.",
    )
    audio_as_url: Optional[bool] = Field(
        default=None,
        description="When true, post-call audio webhooks carry a download link to the stored recording (`audio_url`, valid for 24 hours) instead of the base64 MP3 (`full_audio`). Cannot be enabled in zero retention mode or with conversation encryption. The MP3 is still sent when the recording is not stored, and for unredacted audio.",
    )
    send_audio: Optional[bool] = Field(
        default=None,
        description="DEPRECATED: Use 'events' field instead. Whether to send audio data with post-call webhooks for ConvAI conversations",
    )
