from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .reseller_welcome_copy import ResellerWelcomeCopy
from .welcome_email_preview import WelcomeEmailPreview

ResellerWelcomeEmailResponseLanguage = typing.Union[
    typing.Literal["en", "pt-br"], typing.Any
]


class ResellerWelcomeEmailResponse(BaseModel):
    """ResellerWelcomeEmailResponse

    :param copy_: copy_
    :type copy_: ResellerWelcomeCopy
    :param is_default: is_default
    :type is_default: bool
    :param language: language
    :type language: ResellerWelcomeEmailResponseLanguage
    :param allowed_placeholders: allowed_placeholders
    :type allowed_placeholders: List[str]
    :param preview: What the dashboard preview needs besides the copy, worked out as the send would.
    :type preview: WelcomeEmailPreview
    """

    copy_: ResellerWelcomeCopy = Field(
        validation_alias="copy", serialization_alias="copy"
    )
    is_default: bool
    language: ResellerWelcomeEmailResponseLanguage
    allowed_placeholders: List[str]
    preview: WelcomeEmailPreview = Field(
        description="What the dashboard preview needs besides the copy, worked out as the send would."
    )
