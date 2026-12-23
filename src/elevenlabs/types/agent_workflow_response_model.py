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
from .workflow_edge_model_output import WorkflowEdgeModelOutput
from .workflow_start_node_model_output import WorkflowStartNodeModelOutput
from .workflow_end_node_model_output import WorkflowEndNodeModelOutput
from .workflow_phone_number_node_model_output import WorkflowPhoneNumberNodeModelOutput
from .workflow_override_agent_node_model_output import (
    WorkflowOverrideAgentNodeModelOutput,
)
from .workflow_standalone_agent_node_model_output import (
    WorkflowStandaloneAgentNodeModelOutput,
)
from .workflow_tool_node_model_output import WorkflowToolNodeModelOutput
from .workflow_start_procedure_node_model_output import (
    WorkflowStartProcedureNodeModelOutput,
)
from .workflow_say_node_model_output import WorkflowSayNodeModelOutput
from .workflow_update_state_node_model_output import WorkflowUpdateStateNodeModelOutput


# fernMode variant type for a shared-component member of AgentWorkflowResponseModelNodesValue
class AgentWorkflowResponseModelNodesValue_Start(WorkflowStartNodeModelOutput):
    type: Literal["start"] = Field(default="start")


# fernMode variant type for a shared-component member of AgentWorkflowResponseModelNodesValue
class AgentWorkflowResponseModelNodesValue_End(WorkflowEndNodeModelOutput):
    type: Literal["end"] = Field(default="end")


# fernMode variant type for a shared-component member of AgentWorkflowResponseModelNodesValue
class AgentWorkflowResponseModelNodesValue_PhoneNumber(
    WorkflowPhoneNumberNodeModelOutput
):
    type: Literal["phone_number"] = Field(default="phone_number")


# fernMode variant type for a shared-component member of AgentWorkflowResponseModelNodesValue
class AgentWorkflowResponseModelNodesValue_OverrideAgent(
    WorkflowOverrideAgentNodeModelOutput
):
    type: Literal["override_agent"] = Field(default="override_agent")


# fernMode variant type for a shared-component member of AgentWorkflowResponseModelNodesValue
class AgentWorkflowResponseModelNodesValue_StandaloneAgent(
    WorkflowStandaloneAgentNodeModelOutput
):
    type: Literal["standalone_agent"] = Field(default="standalone_agent")


# fernMode variant type for a shared-component member of AgentWorkflowResponseModelNodesValue
class AgentWorkflowResponseModelNodesValue_Tool(WorkflowToolNodeModelOutput):
    type: Literal["tool"] = Field(default="tool")


# fernMode variant type for a shared-component member of AgentWorkflowResponseModelNodesValue
class AgentWorkflowResponseModelNodesValue_StartProcedure(
    WorkflowStartProcedureNodeModelOutput
):
    type: Literal["start_procedure"] = Field(default="start_procedure")


# fernMode variant type for a shared-component member of AgentWorkflowResponseModelNodesValue
class AgentWorkflowResponseModelNodesValue_Say(WorkflowSayNodeModelOutput):
    type: Literal["say"] = Field(default="say")


# fernMode variant type for a shared-component member of AgentWorkflowResponseModelNodesValue
class AgentWorkflowResponseModelNodesValue_UpdateState(
    WorkflowUpdateStateNodeModelOutput
):
    type: Literal["update_state"] = Field(default="update_state")


# Union type for AgentWorkflowResponseModelNodesValue
# Pydantic selects the member by the value of its "type" field
AgentWorkflowResponseModelNodesValue = Annotated[
    Union[
        AgentWorkflowResponseModelNodesValue_Start,
        AgentWorkflowResponseModelNodesValue_End,
        AgentWorkflowResponseModelNodesValue_PhoneNumber,
        AgentWorkflowResponseModelNodesValue_OverrideAgent,
        AgentWorkflowResponseModelNodesValue_StandaloneAgent,
        AgentWorkflowResponseModelNodesValue_Tool,
        AgentWorkflowResponseModelNodesValue_StartProcedure,
        AgentWorkflowResponseModelNodesValue_Say,
        AgentWorkflowResponseModelNodesValue_UpdateState,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of AgentWorkflowResponseModelNodesValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AgentWorkflowResponseModelNodesValue_adapter: TypeAdapter[Any] = TypeAdapter(
    AgentWorkflowResponseModelNodesValue
)


class AgentWorkflowResponseModel(BaseModel):
    """AgentWorkflowResponseModel

    :param edges: edges
    :type edges: Dict[str, WorkflowEdgeModelOutput]
    :param nodes: nodes
    :type nodes: Dict[str, AgentWorkflowResponseModelNodesValue]
    :param prevent_subagent_loops: Whether to prevent loops in the workflow execution.
    :type prevent_subagent_loops: bool
    """

    edges: Dict[str, WorkflowEdgeModelOutput]
    nodes: Dict[str, AgentWorkflowResponseModelNodesValue]
    prevent_subagent_loops: bool = Field(
        description="Whether to prevent loops in the workflow execution."
    )
