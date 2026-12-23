from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

GuardrailLlmVerdictType = typing.Union[typing.Literal["llm"], typing.Any]


class GuardrailLlmVerdict(BaseModel):
    """GuardrailLlmVerdict

    :param type: type, defaults to None
    :type type: GuardrailLlmVerdictType, optional
    :param rationale: The LLM's explanation for its decision.
    :type rationale: str
    """

    type: Optional[GuardrailLlmVerdictType] = Field(default=None)
    rationale: str = Field(description="The LLM's explanation for its decision.")
