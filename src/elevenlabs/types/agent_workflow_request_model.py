from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from typing import Literal
from .utils.base_model import BaseModel
from .workflow_edge_model_input import WorkflowEdgeModelInput
from .workflow_start_node_model_input import WorkflowStartNodeModelInput
from .workflow_end_node_model_input import WorkflowEndNodeModelInput
from .workflow_phone_number_node_model_input import WorkflowPhoneNumberNodeModelInput
from .workflow_override_agent_node_model_input import (
    WorkflowOverrideAgentNodeModelInput,
)
from .workflow_standalone_agent_node_model_input import (
    WorkflowStandaloneAgentNodeModelInput,
)
from .workflow_tool_node_model_input import WorkflowToolNodeModelInput
from .workflow_start_procedure_node_model_input import (
    WorkflowStartProcedureNodeModelInput,
)
from .workflow_say_node_model_input import WorkflowSayNodeModelInput
from .workflow_update_state_node_model_input import WorkflowUpdateStateNodeModelInput


# fernMode variant type for a shared-component member of AgentWorkflowRequestModelNodesValue
class AgentWorkflowRequestModelNodesValue_Start(WorkflowStartNodeModelInput):
    type: Literal["start"] = Field(default="start")


# fernMode variant type for a shared-component member of AgentWorkflowRequestModelNodesValue
class AgentWorkflowRequestModelNodesValue_End(WorkflowEndNodeModelInput):
    type: Literal["end"] = Field(default="end")


# fernMode variant type for a shared-component member of AgentWorkflowRequestModelNodesValue
class AgentWorkflowRequestModelNodesValue_PhoneNumber(
    WorkflowPhoneNumberNodeModelInput
):
    type: Literal["phone_number"] = Field(default="phone_number")


# fernMode variant type for a shared-component member of AgentWorkflowRequestModelNodesValue
class AgentWorkflowRequestModelNodesValue_OverrideAgent(
    WorkflowOverrideAgentNodeModelInput
):
    type: Literal["override_agent"] = Field(default="override_agent")


# fernMode variant type for a shared-component member of AgentWorkflowRequestModelNodesValue
class AgentWorkflowRequestModelNodesValue_StandaloneAgent(
    WorkflowStandaloneAgentNodeModelInput
):
    type: Literal["standalone_agent"] = Field(default="standalone_agent")


# fernMode variant type for a shared-component member of AgentWorkflowRequestModelNodesValue
class AgentWorkflowRequestModelNodesValue_Tool(WorkflowToolNodeModelInput):
    type: Literal["tool"] = Field(default="tool")


# fernMode variant type for a shared-component member of AgentWorkflowRequestModelNodesValue
class AgentWorkflowRequestModelNodesValue_StartProcedure(
    WorkflowStartProcedureNodeModelInput
):
    type: Literal["start_procedure"] = Field(default="start_procedure")


# fernMode variant type for a shared-component member of AgentWorkflowRequestModelNodesValue
class AgentWorkflowRequestModelNodesValue_Say(WorkflowSayNodeModelInput):
    type: Literal["say"] = Field(default="say")


# fernMode variant type for a shared-component member of AgentWorkflowRequestModelNodesValue
class AgentWorkflowRequestModelNodesValue_UpdateState(
    WorkflowUpdateStateNodeModelInput
):
    type: Literal["update_state"] = Field(default="update_state")


# Union type for AgentWorkflowRequestModelNodesValue
# Pydantic selects the member by the value of its "type" field
AgentWorkflowRequestModelNodesValue = Annotated[
    Union[
        AgentWorkflowRequestModelNodesValue_Start,
        AgentWorkflowRequestModelNodesValue_End,
        AgentWorkflowRequestModelNodesValue_PhoneNumber,
        AgentWorkflowRequestModelNodesValue_OverrideAgent,
        AgentWorkflowRequestModelNodesValue_StandaloneAgent,
        AgentWorkflowRequestModelNodesValue_Tool,
        AgentWorkflowRequestModelNodesValue_StartProcedure,
        AgentWorkflowRequestModelNodesValue_Say,
        AgentWorkflowRequestModelNodesValue_UpdateState,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of AgentWorkflowRequestModelNodesValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AgentWorkflowRequestModelNodesValue_adapter: TypeAdapter[Any] = TypeAdapter(
    AgentWorkflowRequestModelNodesValue
)


class AgentWorkflowRequestModel(BaseModel):
    """AgentWorkflowRequestModel

    :param edges: edges, defaults to None
    :type edges: Dict[str, WorkflowEdgeModelInput], optional
    :param nodes: nodes, defaults to None
    :type nodes: Dict[str, AgentWorkflowRequestModelNodesValue], optional
    :param prevent_subagent_loops: Whether to prevent loops in the workflow execution., defaults to None
    :type prevent_subagent_loops: bool, optional
    """

    edges: Optional[Dict[str, WorkflowEdgeModelInput]] = Field(default=None)
    nodes: Optional[Dict[str, AgentWorkflowRequestModelNodesValue]] = Field(
        default=None
    )
    prevent_subagent_loops: Optional[bool] = Field(
        default=None, description="Whether to prevent loops in the workflow execution."
    )
