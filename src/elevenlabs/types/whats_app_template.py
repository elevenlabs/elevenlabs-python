from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .whats_app_template_component import WhatsAppTemplateComponent

WhatsAppTemplateParameterFormat = typing.Union[
    typing.Literal["POSITIONAL", "NAMED"], typing.Any
]


class WhatsAppTemplate(BaseModel):
    """WhatsAppTemplate

    :param name: name
    :type name: str
    :param language: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/supported-languages
    :type language: str
    :param parameter_format: parameter_format, defaults to None
    :type parameter_format: WhatsAppTemplateParameterFormat, optional
    :param components: components
    :type components: List[WhatsAppTemplateComponent]
    :param category: https://developers.facebook.com/docs/graph-api/reference/whats-app-business-account/message_templates/, defaults to None
    :type category: str, optional
    """

    name: str
    language: str = Field(
        description="https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/supported-languages"
    )
    parameter_format: Optional[WhatsAppTemplateParameterFormat] = Field(default=None)
    components: List[WhatsAppTemplateComponent]
    category: Optional[str] = Field(
        default=None,
        description="https://developers.facebook.com/docs/graph-api/reference/whats-app-business-account/message_templates/",
    )
