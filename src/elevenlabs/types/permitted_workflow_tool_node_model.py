from __future__ import annotations
import typing
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .withheld import Withheld
from .permitted_position import PermittedPosition
from .workflow_tool_locator import WorkflowToolLocator

PermittedWorkflowToolNodeModelType = typing.Union[typing.Literal["tool"], typing.Any]

# Union type for PermittedWorkflowToolNodeModelLabel
# Pydantic will attempt to validate against each type in order
PermittedWorkflowToolNodeModelLabel = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowToolNodeModelLabel
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowToolNodeModelLabel_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowToolNodeModelLabel
)


# Union type for PermittedWorkflowToolNodeModelPosition
# Pydantic will attempt to validate against each type in order
PermittedWorkflowToolNodeModelPosition = Union[PermittedPosition, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowToolNodeModelPosition
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowToolNodeModelPosition_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowToolNodeModelPosition
)


# Union type for PermittedWorkflowToolNodeModelEdgeOrder
# Pydantic will attempt to validate against each type in order
PermittedWorkflowToolNodeModelEdgeOrder = Union[List[str], Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowToolNodeModelEdgeOrder
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowToolNodeModelEdgeOrder_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowToolNodeModelEdgeOrder
)


# Union type for PermittedWorkflowToolNodeModelTools
# Pydantic will attempt to validate against each type in order
PermittedWorkflowToolNodeModelTools = Union[List[WorkflowToolLocator], Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowToolNodeModelTools
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowToolNodeModelTools_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowToolNodeModelTools
)


class PermittedWorkflowToolNodeModel(BaseModel):
    """PermittedWorkflowToolNodeModel

    :param type: type
    :type type: PermittedWorkflowToolNodeModelType
    :param label: Human-readable label for the node used throughout the UI.
    :type label: PermittedWorkflowToolNodeModelLabel
    :param position: Position of the node in the workflow.
    :type position: PermittedWorkflowToolNodeModelPosition
    :param edge_order: The ids of outgoing edges in the order they should be evaluated.
    :type edge_order: PermittedWorkflowToolNodeModelEdgeOrder
    :param tools: List of tools to execute in parallel. The entire node is considered successful if all tools are executed successfully.
    :type tools: PermittedWorkflowToolNodeModelTools
    """

    type: PermittedWorkflowToolNodeModelType = Field(default="tool")
    label: Optional[PermittedWorkflowToolNodeModelLabel] = Field(
        description="Human-readable label for the node used throughout the UI."
    )
    position: PermittedWorkflowToolNodeModelPosition = Field(
        description="Position of the node in the workflow."
    )
    edge_order: PermittedWorkflowToolNodeModelEdgeOrder = Field(
        description="The ids of outgoing edges in the order they should be evaluated."
    )
    tools: PermittedWorkflowToolNodeModelTools = Field(
        description="List of tools to execute in parallel. The entire node is considered successful if all tools are executed successfully."
    )
