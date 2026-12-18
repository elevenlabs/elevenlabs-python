from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

GuardrailUnknownVerdictType = typing.Union[typing.Literal["unknown"], typing.Any]


class GuardrailUnknownVerdict(BaseModel):
    """GuardrailUnknownVerdict

    :param type: type, defaults to None
    :type type: GuardrailUnknownVerdictType, optional
    """

    type: Optional[GuardrailUnknownVerdictType] = Field(default=None)
