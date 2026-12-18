from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SubtitlingPaymentIssueErrorMessageType = typing.Union[
    typing.Literal["payment_issue"], typing.Any
]


class SubtitlingPaymentIssueError(BaseModel):
    """SubtitlingPaymentIssueError

    :param message_type: message_type
    :type message_type: SubtitlingPaymentIssueErrorMessageType
    :param error: error
    :type error: str
    """

    message_type: SubtitlingPaymentIssueErrorMessageType = Field(
        default="payment_issue"
    )
    error: str
