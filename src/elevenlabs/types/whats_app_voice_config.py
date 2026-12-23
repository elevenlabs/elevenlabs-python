from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

WhatsAppVoiceConfigMode = typing.Union[typing.Literal["voice"], typing.Any]


class WhatsAppVoiceConfig(BaseModel):
    """WhatsAppVoiceConfig

    :param mode: mode, defaults to None
    :type mode: WhatsAppVoiceConfigMode, optional
    :param whatsapp_call_permission_request_template_name: The approved template that asks the contact for permission to call.
    :type whatsapp_call_permission_request_template_name: str
    :param whatsapp_call_permission_request_template_language_code: The language code of that template.
    :type whatsapp_call_permission_request_template_language_code: str
    """

    mode: Optional[WhatsAppVoiceConfigMode] = Field(default=None)
    whatsapp_call_permission_request_template_name: str = Field(
        description="The approved template that asks the contact for permission to call."
    )
    whatsapp_call_permission_request_template_language_code: str = Field(
        description="The language code of that template."
    )
