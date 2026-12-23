from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SubtitlingUnacceptedTermsErrorMessageType = typing.Union[
    typing.Literal["unaccepted_terms"], typing.Any
]


class SubtitlingUnacceptedTermsError(BaseModel):
    """SubtitlingUnacceptedTermsError

    :param message_type: message_type
    :type message_type: SubtitlingUnacceptedTermsErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: SubtitlingUnacceptedTermsErrorMessageType = Field(
        default="unaccepted_terms"
    )
    error: str
