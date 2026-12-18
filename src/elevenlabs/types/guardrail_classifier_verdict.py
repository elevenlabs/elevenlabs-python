from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

GuardrailClassifierVerdictType = typing.Union[typing.Literal["classifier"], typing.Any]


class GuardrailClassifierVerdict(BaseModel):
    """GuardrailClassifierVerdict

    :param type: type, defaults to None
    :type type: GuardrailClassifierVerdictType, optional
    :param score: Classifier score for the triggered category, from 0 to 1.
    :type score: float
    :param threshold: Score at or above which the guardrail triggers.
    :type threshold: float
    """

    type: Optional[GuardrailClassifierVerdictType] = Field(default=None)
    score: float = Field(
        description="Classifier score for the triggered category, from 0 to 1."
    )
    threshold: float = Field(
        description="Score at or above which the guardrail triggers."
    )
