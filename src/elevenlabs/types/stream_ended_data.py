from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .agent_output_status import AgentOutputStatus
from .agent_output_error import AgentOutputError
from .client_tool_call_required_action import ClientToolCallRequiredAction


class StreamEndedData(BaseModel):
    """StreamEndedData

    :param status: status
    :type status: AgentOutputStatus
    :param error: error, defaults to None
    :type error: AgentOutputError, optional
    :param required_actions: The actions the agent waits on. Answer each `client_tool_call` with a `client_tool_result` item in `input` to continue., defaults to None
    :type required_actions: List[ClientToolCallRequiredAction], optional
    """

    status: AgentOutputStatus
    error: Optional[AgentOutputError] = Field(default=None)
    required_actions: Optional[List[ClientToolCallRequiredAction]] = Field(
        default=None,
        description="The actions the agent waits on. Answer each `client_tool_call` with a `client_tool_result` item in `input` to continue.",
    )
