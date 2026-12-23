from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SessionStateResetMessageType = typing.Union[
    typing.Literal["session_state_reset"], typing.Any
]


class SessionStateReset(BaseModel):
    """SessionStateReset

    :param message_type: message_type, defaults to None
    :type message_type: SessionStateResetMessageType, optional
    :param previous_session_id: previous_session_id
    :type previous_session_id: str
    :param reason: reason
    :type reason: str
    """

    message_type: Optional[SessionStateResetMessageType] = Field(default=None)
    previous_session_id: str
    reason: str
