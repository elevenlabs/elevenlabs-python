from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

UnitTestGuardrailTriggerEvaluationModelType = typing.Union[
    typing.Literal["any"], typing.Any
]


class UnitTestGuardrailTriggerEvaluationModel(BaseModel):
    """UnitTestGuardrailTriggerEvaluationModel

    :param type: Match any guardrail triggered by the generated turn., defaults to None
    :type type: UnitTestGuardrailTriggerEvaluationModelType, optional
    """

    type: Optional[UnitTestGuardrailTriggerEvaluationModelType] = Field(
        default=None, description="Match any guardrail triggered by the generated turn."
    )
