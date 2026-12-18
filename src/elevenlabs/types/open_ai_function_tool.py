from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel

OpenAiFunctionToolType = typing.Union[typing.Literal["function"], typing.Any]


class OpenAiFunctionTool(BaseModel):
    """OpenAiFunctionTool

    :param type: type, defaults to None
    :type type: OpenAiFunctionToolType, optional
    :param name: name
    :type name: str
    :param description: description, defaults to None
    :type description: str, optional
    :param parameters: parameters, defaults to None
    :type parameters: Dict[str, Any], optional
    :param response_timeout_secs: ElevenLabs extension: seconds to wait for this function's output before the call times out. Between 1 and 120, or -1 to wait indefinitely. Defaults to 20., defaults to None
    :type response_timeout_secs: int, optional
    """

    type: Optional[OpenAiFunctionToolType] = Field(default=None)
    name: str
    description: Optional[str] = Field(default=None)
    parameters: Optional[Dict[str, Any]] = Field(default=None)
    response_timeout_secs: Optional[int] = Field(
        default=None,
        description="ElevenLabs extension: seconds to wait for this function's output before the call times out. Between 1 and 120, or -1 to wait indefinitely. Defaults to 20.",
    )
