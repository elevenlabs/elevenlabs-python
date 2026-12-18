from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel

ClientToolCallRequiredActionType = typing.Union[
    typing.Literal["client_tool_call"], typing.Any
]


class ClientToolCallRequiredAction(BaseModel):
    """ClientToolCallRequiredAction

    :param type: type, defaults to None
    :type type: ClientToolCallRequiredActionType, optional
    :param tool_call_id: tool_call_id
    :type tool_call_id: str
    :param tool_name: tool_name
    :type tool_name: str
    :param parameters: parameters
    :type parameters: Dict[str, Any]
    """

    type: Optional[ClientToolCallRequiredActionType] = Field(default=None)
    tool_call_id: str
    tool_name: str
    parameters: Dict[str, Any]
