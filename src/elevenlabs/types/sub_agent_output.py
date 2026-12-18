from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .object_json_schema_property_output import ObjectJsonSchemaPropertyOutput

SubAgentOutputExecutionMode = typing.Union[
    typing.Literal["immediate", "async"], typing.Any
]


class SubAgentOutput(BaseModel):
    """SubAgentOutput

    :param execution_mode: Whether to wait for the reply, or keep going and get it later in the conversation., defaults to None
    :type execution_mode: SubAgentOutputExecutionMode, optional
    :param timeout_secs: How long the agent may run before it's stopped., defaults to None
    :type timeout_secs: int, optional
    :param agent_id: The agent to run. Must be in the same workspace.
    :type agent_id: str
    :param branch_id: The branch to run. Defaults to the agent's live deployment., defaults to None
    :type branch_id: str, optional
    :param description: What the agent is for. Shown to the LLM when it picks an agent.
    :type description: str
    :param parameters: Values passed to the agent as dynamic variables., defaults to None
    :type parameters: ObjectJsonSchemaPropertyOutput, optional
    """

    execution_mode: Optional[SubAgentOutputExecutionMode] = Field(
        default=None,
        description="Whether to wait for the reply, or keep going and get it later in the conversation.",
    )
    timeout_secs: Optional[int] = Field(
        default=None, description="How long the agent may run before it's stopped."
    )
    agent_id: str = Field(
        description="The agent to run. Must be in the same workspace."
    )
    branch_id: Optional[str] = Field(
        default=None,
        description="The branch to run. Defaults to the agent's live deployment.",
    )
    description: str = Field(
        description="What the agent is for. Shown to the LLM when it picks an agent."
    )
    parameters: Optional[ObjectJsonSchemaPropertyOutput] = Field(
        default=None, description="Values passed to the agent as dynamic variables."
    )
