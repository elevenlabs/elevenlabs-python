from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .submit_whats_app_template_ref import SubmitWhatsAppTemplateRef

SubmitWhatsAppMessageConfigMode = typing.Union[typing.Literal["message"], typing.Any]


class SubmitWhatsAppMessageConfig(BaseModel):
    """SubmitWhatsAppMessageConfig

    :param mode: mode, defaults to None
    :type mode: SubmitWhatsAppMessageConfigMode, optional
    :param template: Names the approved Meta template to send. The server loads the template itself, so the client never supplies its components.
    :type template: SubmitWhatsAppTemplateRef
    """

    mode: Optional[SubmitWhatsAppMessageConfigMode] = Field(default=None)
    template: SubmitWhatsAppTemplateRef = Field(
        description="Names the approved Meta template to send. The server loads the template itself, so the client never supplies its components."
    )
