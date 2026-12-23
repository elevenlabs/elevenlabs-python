from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .whats_app_template import WhatsAppTemplate

WhatsAppMessageConfigMode = typing.Union[typing.Literal["message"], typing.Any]


class WhatsAppMessageConfig(BaseModel):
    """WhatsAppMessageConfig

    :param mode: mode, defaults to None
    :type mode: WhatsAppMessageConfigMode, optional
    :param template: template
    :type template: WhatsAppTemplate
    """

    mode: Optional[WhatsAppMessageConfigMode] = Field(default=None)
    template: WhatsAppTemplate
