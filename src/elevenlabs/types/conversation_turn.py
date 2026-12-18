from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .agent_output_status import AgentOutputStatus
from .text_output_item import TextOutputItem
from .agent_output_error import AgentOutputError
from .client_tool_call_required_action import ClientToolCallRequiredAction


class ConversationTurn(BaseModel):
    """ConversationTurn

    :param turn_id: turn_id
    :type turn_id: str
    :param status: status
    :type status: AgentOutputStatus
    :param output: output, defaults to None
    :type output: List[TextOutputItem], optional
    :param error: error, defaults to None
    :type error: AgentOutputError, optional
    :param required_actions: The actions the agent waits on. Answer each `client_tool_call` with a `client_tool_result` item in `input` to continue., defaults to None
    :type required_actions: List[ClientToolCallRequiredAction], optional
    :param stream_cursor: Resume token for this turn's event stream. Present while the turn is in progress; pass it as Last-Event-ID to stream the turn's events., defaults to None
    :type stream_cursor: str, optional
    """

    turn_id: str
    status: AgentOutputStatus
    output: Optional[List[TextOutputItem]] = Field(default=None)
    error: Optional[AgentOutputError] = Field(default=None)
    required_actions: Optional[List[ClientToolCallRequiredAction]] = Field(
        default=None,
        description="The actions the agent waits on. Answer each `client_tool_call` with a `client_tool_result` item in `input` to continue.",
    )
    stream_cursor: Optional[str] = Field(
        default=None,
        description="Resume token for this turn's event stream. Present while the turn is in progress; pass it as Last-Event-ID to stream the turn's events.",
    )
