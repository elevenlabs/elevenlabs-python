from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SayNodePromptMessageOutputType = typing.Union[typing.Literal["prompt"], typing.Any]


class SayNodePromptMessageOutput(BaseModel):
    """SayNodePromptMessageOutput

    :param type: type
    :type type: SayNodePromptMessageOutputType
    :param prompt: Description of the message the LLM should generate. It is appended to the agent's system prompt while this node is active.
    :type prompt: str
    """

    type: SayNodePromptMessageOutputType = Field(default="prompt")
    prompt: str = Field(
        description="Description of the message the LLM should generate. It is appended to the agent's system prompt while this node is active."
    )
