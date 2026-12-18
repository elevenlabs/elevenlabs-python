from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

TranslatePaymentIssueErrorMessageType = typing.Union[
    typing.Literal["payment_issue"], typing.Any
]


class TranslatePaymentIssueError(BaseModel):
    """TranslatePaymentIssueError

    :param message_type: message_type
    :type message_type: TranslatePaymentIssueErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: TranslatePaymentIssueErrorMessageType = Field(default="payment_issue")
    error: str
