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
from .permitted_workflow_edge_model import PermittedWorkflowEdgeModel
from .withheld import Withheld
from .permitted_workflow_start_node_model import PermittedWorkflowStartNodeModel
from .permitted_workflow_end_node_model import PermittedWorkflowEndNodeModel
from .permitted_workflow_phone_number_node_model import (
    PermittedWorkflowPhoneNumberNodeModel,
)
from .permitted_workflow_override_agent_node_model import (
    PermittedWorkflowOverrideAgentNodeModel,
)
from .permitted_workflow_standalone_agent_node_model import (
    PermittedWorkflowStandaloneAgentNodeModel,
)
from .permitted_workflow_say_node_model import PermittedWorkflowSayNodeModel
from .permitted_workflow_tool_node_model import PermittedWorkflowToolNodeModel
from .permitted_workflow_update_state_node_model import (
    PermittedWorkflowUpdateStateNodeModel,
)
from .permitted_workflow_start_procedure_node_model import (
    PermittedWorkflowStartProcedureNodeModel,
)

# Union type for PermittedAgentWorkflowResponseModelEdges
# Pydantic will attempt to validate against each type in order
PermittedAgentWorkflowResponseModelEdges = Union[
    Dict[str, PermittedWorkflowEdgeModel], Withheld
]
# TypeAdapter for runtime validation of PermittedAgentWorkflowResponseModelEdges
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentWorkflowResponseModelEdges_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedAgentWorkflowResponseModelEdges
)


# fernMode variant type for a shared-component member of Nodes1
class Nodes1_Start(PermittedWorkflowStartNodeModel):
    type: Literal["start"] = Field(default="start")


# fernMode variant type for a shared-component member of Nodes1
class Nodes1_End(PermittedWorkflowEndNodeModel):
    type: Literal["end"] = Field(default="end")


# fernMode variant type for a shared-component member of Nodes1
class Nodes1_PhoneNumber(PermittedWorkflowPhoneNumberNodeModel):
    type: Literal["phone_number"] = Field(default="phone_number")


# fernMode variant type for a shared-component member of Nodes1
class Nodes1_OverrideAgent(PermittedWorkflowOverrideAgentNodeModel):
    type: Literal["override_agent"] = Field(default="override_agent")


# fernMode variant type for a shared-component member of Nodes1
class Nodes1_StandaloneAgent(PermittedWorkflowStandaloneAgentNodeModel):
    type: Literal["standalone_agent"] = Field(default="standalone_agent")


# fernMode variant type for a shared-component member of Nodes1
class Nodes1_Say(PermittedWorkflowSayNodeModel):
    type: Literal["say"] = Field(default="say")


# fernMode variant type for a shared-component member of Nodes1
class Nodes1_Tool(PermittedWorkflowToolNodeModel):
    type: Literal["tool"] = Field(default="tool")


# fernMode variant type for a shared-component member of Nodes1
class Nodes1_UpdateState(PermittedWorkflowUpdateStateNodeModel):
    type: Literal["update_state"] = Field(default="update_state")


# fernMode variant type for a shared-component member of Nodes1
class Nodes1_StartProcedure(PermittedWorkflowStartProcedureNodeModel):
    type: Literal["start_procedure"] = Field(default="start_procedure")


# Union type for Nodes1
# Pydantic selects the member by the value of its "type" field
Nodes1 = Annotated[
    Union[
        Nodes1_Start,
        Nodes1_End,
        Nodes1_PhoneNumber,
        Nodes1_OverrideAgent,
        Nodes1_StandaloneAgent,
        Nodes1_Say,
        Nodes1_Tool,
        Nodes1_UpdateState,
        Nodes1_StartProcedure,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of Nodes1
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

Nodes1_adapter: TypeAdapter[Any] = TypeAdapter(Nodes1)


# Union type for PermittedAgentWorkflowResponseModelNodes
# Pydantic will attempt to validate against each type in order
PermittedAgentWorkflowResponseModelNodes = Union[Dict[str, Nodes1], Withheld]
# TypeAdapter for runtime validation of PermittedAgentWorkflowResponseModelNodes
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentWorkflowResponseModelNodes_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedAgentWorkflowResponseModelNodes
)


# Union type for PermittedAgentWorkflowResponseModelPreventSubagentLoops
# Pydantic will attempt to validate against each type in order
PermittedAgentWorkflowResponseModelPreventSubagentLoops = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedAgentWorkflowResponseModelPreventSubagentLoops
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedAgentWorkflowResponseModelPreventSubagentLoops_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedAgentWorkflowResponseModelPreventSubagentLoops)
)


class PermittedAgentWorkflowResponseModel(BaseModel):
    """PermittedAgentWorkflowResponseModel

    :param edges: edges
    :type edges: PermittedAgentWorkflowResponseModelEdges
    :param nodes: nodes
    :type nodes: PermittedAgentWorkflowResponseModelNodes
    :param prevent_subagent_loops: Whether to prevent loops in the workflow execution.
    :type prevent_subagent_loops: PermittedAgentWorkflowResponseModelPreventSubagentLoops
    """

    edges: PermittedAgentWorkflowResponseModelEdges
    nodes: PermittedAgentWorkflowResponseModelNodes
    prevent_subagent_loops: PermittedAgentWorkflowResponseModelPreventSubagentLoops = (
        Field(description="Whether to prevent loops in the workflow execution.")
    )
