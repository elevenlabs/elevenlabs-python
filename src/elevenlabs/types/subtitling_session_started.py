from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

SubtitlingSessionStartedMessageType = typing.Union[
    typing.Literal["session_started"], typing.Any
]


class SubtitlingSessionStarted(BaseModel):
    """SubtitlingSessionStarted

    :param message_type: message_type
    :type message_type: SubtitlingSessionStartedMessageType
    :param session_id: session_id
    :type session_id: str
    :param client_session_id: client_session_id, defaults to None
    :type client_session_id: str, optional
    """

    message_type: SubtitlingSessionStartedMessageType = Field(default="session_started")
    session_id: str
    client_session_id: Optional[str] = Field(default=None)
