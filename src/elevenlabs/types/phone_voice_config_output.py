from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .twilio_machine_detection_config import TwilioMachineDetectionConfig

PhoneVoiceConfigOutputMode = typing.Union[typing.Literal["voice"], typing.Any]


class PhoneVoiceConfigOutput(BaseModel):
    """PhoneVoiceConfigOutput

    :param ringing_timeout_secs: How long to ring the recipient before giving up, in seconds. Note that this will also be limited by the provider's own constraints., defaults to None
    :type ringing_timeout_secs: int, optional
    :param twilio_call_recording_enabled: Whether to record the call using Twilio call recording. Ignored for non-Twilio providers. Recordings are stored in your Twilio account., defaults to None
    :type twilio_call_recording_enabled: bool, optional
    :param twilio_machine_detection: Configuration for Twilio's carrier-level answering machine detection (AMD). Omit or set to null to disable it. Ignored for non-Twilio providers and for inbound calls. The resulting verdict is delivered as its own `answering_machine_detection` webhook event, which requires that event to be enabled on the workspace or agent webhook settings; it is not part of the conversation or the post-call webhook. Detection runs asynchronously so it never delays the start of the conversation, and the verdict can arrive at any point during the call -- with `detect_message_end`, even after it has ended. Twilio bills separately for AMD., defaults to None
    :type twilio_machine_detection: TwilioMachineDetectionConfig, optional
    :param mode: mode, defaults to None
    :type mode: PhoneVoiceConfigOutputMode, optional
    """

    ringing_timeout_secs: Optional[int] = Field(
        default=None,
        description="How long to ring the recipient before giving up, in seconds. Note that this will also be limited by the provider's own constraints.",
    )
    twilio_call_recording_enabled: Optional[bool] = Field(
        default=None,
        description="Whether to record the call using Twilio call recording. Ignored for non-Twilio providers. Recordings are stored in your Twilio account.",
    )
    twilio_machine_detection: Optional[TwilioMachineDetectionConfig] = Field(
        default=None,
        description="Configuration for Twilio's carrier-level answering machine detection (AMD). Omit or set to null to disable it. Ignored for non-Twilio providers and for inbound calls. The resulting verdict is delivered as its own `answering_machine_detection` webhook event, which requires that event to be enabled on the workspace or agent webhook settings; it is not part of the conversation or the post-call webhook. Detection runs asynchronously so it never delays the start of the conversation, and the verdict can arrive at any point during the call -- with `detect_message_end`, even after it has ended. Twilio bills separately for AMD.",
    )
    mode: Optional[PhoneVoiceConfigOutputMode] = Field(default=None)
