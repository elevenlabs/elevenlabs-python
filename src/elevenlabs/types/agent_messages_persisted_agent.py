from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .agent_messages_overrides import AgentMessagesOverrides

AgentMessagesPersistedAgentType = typing.Union[typing.Literal["persisted"], typing.Any]


class AgentMessagesPersistedAgent(BaseModel):
    """AgentMessagesPersistedAgent

    :param type: type
    :type type: AgentMessagesPersistedAgentType
    :param agent_id: agent_id
    :type agent_id: str
    :param branch_id: ID of the agent branch to use for this conversation, defaults to None
    :type branch_id: str, optional
    :param overrides: overrides, defaults to None
    :type overrides: AgentMessagesOverrides, optional
    """

    type: AgentMessagesPersistedAgentType = Field(default="persisted")
    agent_id: str
    branch_id: Optional[str] = Field(
        default=None, description="ID of the agent branch to use for this conversation"
    )
    overrides: Optional[AgentMessagesOverrides] = Field(default=None)
