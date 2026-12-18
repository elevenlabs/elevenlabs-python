from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

Type1 = typing.Union[typing.Literal["agent_response"], typing.Any]


class AgentResponse(BaseModel):
    """AgentResponse

    :param type: type
    :type type: Type1
    :param event_id: event_id
    :type event_id: int
    :param content: content, defaults to None
    :type content: str, optional
    :param is_final: is_final, defaults to None
    :type is_final: bool, optional
    """

    type: Type1 = Field(default="agent_response")
    event_id: int
    content: Optional[str] = Field(default=None)
    is_final: Optional[bool] = Field(default=None)
