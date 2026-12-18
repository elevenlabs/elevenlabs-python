from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class WhatsAppTemplateComponentButton(BaseModel):
    """WhatsAppTemplateComponentButton

    :param type: type
    :type type: str
    :param text: text, defaults to None
    :type text: str, optional
    :param url: url, defaults to None
    :type url: str, optional
    """

    type: str
    text: Optional[str] = Field(default=None)
    url: Optional[str] = Field(default=None)
