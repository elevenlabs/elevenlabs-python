from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .agent_messages_persisted_agent import AgentMessagesPersistedAgent


class CreateAgentConversationRequest(BaseModel):
    """CreateAgentConversationRequest

    :param agent: agent
    :type agent: AgentMessagesPersistedAgent
    :param environment: The environment to use for resolving environment variables (e.g. 'production', 'staging'). Defaults to the branch's environment, then 'production'., defaults to None
    :type environment: str, optional
    :param user_id: ID of the end user participating in this conversation (for agent owner's user identification), defaults to None
    :type user_id: str, optional
    :param dynamic_variables: dynamic_variables, defaults to None
    :type dynamic_variables: Dict[str, Any], optional
    """

    agent: AgentMessagesPersistedAgent
    environment: Optional[str] = Field(
        default=None,
        description="The environment to use for resolving environment variables (e.g. 'production', 'staging'). Defaults to the branch's environment, then 'production'.",
    )
    user_id: Optional[str] = Field(
        default=None,
        description="ID of the end user participating in this conversation (for agent owner's user identification)",
    )
    dynamic_variables: Optional[Dict[str, Any]] = Field(default=None)
