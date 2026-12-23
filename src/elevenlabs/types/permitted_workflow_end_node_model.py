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
from .workflow_end_node_outcome import WorkflowEndNodeOutcome

PermittedWorkflowEndNodeModelType = typing.Union[typing.Literal["end"], typing.Any]

# Union type for PermittedWorkflowEndNodeModelLabel
# Pydantic will attempt to validate against each type in order
PermittedWorkflowEndNodeModelLabel = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowEndNodeModelLabel
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowEndNodeModelLabel_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowEndNodeModelLabel
)


# Union type for PermittedWorkflowEndNodeModelPosition
# Pydantic will attempt to validate against each type in order
PermittedWorkflowEndNodeModelPosition = Union[PermittedPosition, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowEndNodeModelPosition
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowEndNodeModelPosition_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowEndNodeModelPosition
)


# Union type for PermittedWorkflowEndNodeModelEdgeOrder
# Pydantic will attempt to validate against each type in order
PermittedWorkflowEndNodeModelEdgeOrder = Union[List[str], Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowEndNodeModelEdgeOrder
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowEndNodeModelEdgeOrder_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowEndNodeModelEdgeOrder
)


# Union type for PermittedWorkflowEndNodeModelOutcome
# Pydantic will attempt to validate against each type in order
PermittedWorkflowEndNodeModelOutcome = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowEndNodeModelOutcome
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowEndNodeModelOutcome_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowEndNodeModelOutcome
)


class PermittedWorkflowEndNodeModel(BaseModel):
    """PermittedWorkflowEndNodeModel

    :param type: type
    :type type: PermittedWorkflowEndNodeModelType
    :param label: Human-readable label for the node used throughout the UI.
    :type label: PermittedWorkflowEndNodeModelLabel
    :param position: Position of the node in the workflow.
    :type position: PermittedWorkflowEndNodeModelPosition
    :param edge_order: The ids of outgoing edges in the order they should be evaluated.
    :type edge_order: PermittedWorkflowEndNodeModelEdgeOrder
    :param outcome: Whether reaching this End node ends the conversation as a success or a failure.
    :type outcome: PermittedWorkflowEndNodeModelOutcome
    """

    type: PermittedWorkflowEndNodeModelType = Field(default="end")
    label: Optional[PermittedWorkflowEndNodeModelLabel] = Field(
        description="Human-readable label for the node used throughout the UI."
    )
    position: PermittedWorkflowEndNodeModelPosition = Field(
        description="Position of the node in the workflow."
    )
    edge_order: PermittedWorkflowEndNodeModelEdgeOrder = Field(
        description="The ids of outgoing edges in the order they should be evaluated."
    )
    outcome: PermittedWorkflowEndNodeModelOutcome = Field(
        description="Whether reaching this End node ends the conversation as a success or a failure."
    )
