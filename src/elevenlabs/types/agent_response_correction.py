from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AgentResponseCorrectionAgentResponseCorrectionEvent(BaseModel):
    """AgentResponseCorrectionAgentResponseCorrectionEvent

    :param original_agent_response: original_agent_response
    :type original_agent_response: str
    :param corrected_agent_response: corrected_agent_response
    :type corrected_agent_response: str
    :param event_id: event_id
    :type event_id: int
    :param response_id: response_id
    :type response_id: str
    """

    original_agent_response: str
    corrected_agent_response: str
    event_id: int
    response_id: str


AgentResponseCorrectionType = typing.Union[
    typing.Literal["agent_response_correction"], typing.Any
]


class AgentResponseCorrection(BaseModel):
    """AgentResponseCorrection

    :param agent_response_correction_event: agent_response_correction_event
    :type agent_response_correction_event: AgentResponseCorrectionAgentResponseCorrectionEvent
    :param type: type, defaults to None
    :type type: AgentResponseCorrectionType, optional
    """

    agent_response_correction_event: AgentResponseCorrectionAgentResponseCorrectionEvent
    type: Optional[AgentResponseCorrectionType] = Field(default=None)
