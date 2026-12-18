from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class SubmitWhatsAppTemplateRef(BaseModel):
    """Names the approved Meta template to send. The server loads the template itself, so the client never supplies its components.

    :param name: name
    :type name: str
    :param language: The template's language code, such as `en_US`.
    :type language: str
    """

    name: str
    language: str = Field(description="The template's language code, such as `en_US`.")
