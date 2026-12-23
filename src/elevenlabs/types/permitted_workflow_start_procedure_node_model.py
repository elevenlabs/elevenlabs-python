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

PermittedWorkflowStartProcedureNodeModelType = typing.Union[
    typing.Literal["start_procedure"], typing.Any
]

# Union type for PermittedWorkflowStartProcedureNodeModelLabel
# Pydantic will attempt to validate against each type in order
PermittedWorkflowStartProcedureNodeModelLabel = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowStartProcedureNodeModelLabel
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowStartProcedureNodeModelLabel_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowStartProcedureNodeModelLabel
)


# Union type for PermittedWorkflowStartProcedureNodeModelPosition
# Pydantic will attempt to validate against each type in order
PermittedWorkflowStartProcedureNodeModelPosition = Union[PermittedPosition, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowStartProcedureNodeModelPosition
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowStartProcedureNodeModelPosition_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowStartProcedureNodeModelPosition)
)


# Union type for PermittedWorkflowStartProcedureNodeModelEdgeOrder
# Pydantic will attempt to validate against each type in order
PermittedWorkflowStartProcedureNodeModelEdgeOrder = Union[List[str], Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowStartProcedureNodeModelEdgeOrder
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowStartProcedureNodeModelEdgeOrder_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowStartProcedureNodeModelEdgeOrder)
)


# Union type for PermittedWorkflowStartProcedureNodeModelProcedureId
# Pydantic will attempt to validate against each type in order
PermittedWorkflowStartProcedureNodeModelProcedureId = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowStartProcedureNodeModelProcedureId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowStartProcedureNodeModelProcedureId_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowStartProcedureNodeModelProcedureId)
)


class PermittedWorkflowStartProcedureNodeModel(BaseModel):
    """PermittedWorkflowStartProcedureNodeModel

    :param type: type
    :type type: PermittedWorkflowStartProcedureNodeModelType
    :param label: Human-readable label for the node used throughout the UI.
    :type label: PermittedWorkflowStartProcedureNodeModelLabel
    :param position: Position of the node in the workflow.
    :type position: PermittedWorkflowStartProcedureNodeModelPosition
    :param edge_order: The ids of outgoing edges in the order they should be evaluated.
    :type edge_order: PermittedWorkflowStartProcedureNodeModelEdgeOrder
    :param procedure_id: ID of the procedure to start when the workflow reaches this node.
    :type procedure_id: PermittedWorkflowStartProcedureNodeModelProcedureId
    """

    type: PermittedWorkflowStartProcedureNodeModelType = Field(
        default="start_procedure"
    )
    label: Optional[PermittedWorkflowStartProcedureNodeModelLabel] = Field(
        description="Human-readable label for the node used throughout the UI."
    )
    position: PermittedWorkflowStartProcedureNodeModelPosition = Field(
        description="Position of the node in the workflow."
    )
    edge_order: PermittedWorkflowStartProcedureNodeModelEdgeOrder = Field(
        description="The ids of outgoing edges in the order they should be evaluated."
    )
    procedure_id: PermittedWorkflowStartProcedureNodeModelProcedureId = Field(
        description="ID of the procedure to start when the workflow reaches this node."
    )
