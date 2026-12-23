from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

TranslateUnacceptedTermsErrorMessageType = typing.Union[
    typing.Literal["unaccepted_terms"], typing.Any
]


class TranslateUnacceptedTermsError(BaseModel):
    """TranslateUnacceptedTermsError

    :param message_type: message_type
    :type message_type: TranslateUnacceptedTermsErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: TranslateUnacceptedTermsErrorMessageType = Field(
        default="unaccepted_terms"
    )
    error: str
