from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .whats_app_template_component_button import WhatsAppTemplateComponentButton


class WhatsAppTemplateComponent(BaseModel):
    """WhatsAppTemplateComponent

    :param type: type
    :type type: str
    :param format: format, defaults to None
    :type format: str, optional
    :param text: text, defaults to None
    :type text: str, optional
    :param buttons: buttons, defaults to None
    :type buttons: List[WhatsAppTemplateComponentButton], optional
    """

    type: str
    format: Optional[str] = Field(default=None)
    text: Optional[str] = Field(default=None)
    buttons: Optional[List[WhatsAppTemplateComponentButton]] = Field(default=None)
