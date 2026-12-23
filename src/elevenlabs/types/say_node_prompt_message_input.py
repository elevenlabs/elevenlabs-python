from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SayNodePromptMessageInputType = typing.Union[typing.Literal["prompt"], typing.Any]


class SayNodePromptMessageInput(BaseModel):
    """SayNodePromptMessageInput

    :param type: type, defaults to None
    :type type: SayNodePromptMessageInputType, optional
    :param prompt: Description of the message the LLM should generate. It is appended to the agent's system prompt while this node is active.
    :type prompt: str
    """

    type: Optional[SayNodePromptMessageInputType] = Field(default=None)
    prompt: str = Field(
        description="Description of the message the LLM should generate. It is appended to the agent's system prompt while this node is active."
    )
