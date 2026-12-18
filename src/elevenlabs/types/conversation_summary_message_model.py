from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ConversationSummaryMessageModelRole = typing.Union[
    typing.Literal["user", "agent"], typing.Any
]


class ConversationSummaryMessageModel(BaseModel):
    """ConversationSummaryMessageModel

    :param role: role
    :type role: ConversationSummaryMessageModelRole
    :param message: message
    :type message: str
    """

    role: ConversationSummaryMessageModelRole
    message: str
