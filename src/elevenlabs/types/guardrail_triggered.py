from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class GuardrailTriggeredGuardrailTriggeredEvent(BaseModel):
    """GuardrailTriggeredGuardrailTriggeredEvent

    :param guardrail_name: guardrail_name
    :type guardrail_name: str
    """

    guardrail_name: str


GuardrailTriggeredType = typing.Union[typing.Literal["guardrail_triggered"], typing.Any]


class GuardrailTriggered(BaseModel):
    """GuardrailTriggered

    :param guardrail_triggered_event: guardrail_triggered_event
    :type guardrail_triggered_event: GuardrailTriggeredGuardrailTriggeredEvent
    :param type: type, defaults to None
    :type type: GuardrailTriggeredType, optional
    """

    guardrail_triggered_event: GuardrailTriggeredGuardrailTriggeredEvent
    type: Optional[GuardrailTriggeredType] = Field(default=None)
