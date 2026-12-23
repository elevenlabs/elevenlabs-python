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

PermittedWorkflowStartNodeModelType = typing.Union[typing.Literal["start"], typing.Any]

# Union type for PermittedWorkflowStartNodeModelLabel
# Pydantic will attempt to validate against each type in order
PermittedWorkflowStartNodeModelLabel = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowStartNodeModelLabel
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowStartNodeModelLabel_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowStartNodeModelLabel
)


# Union type for PermittedWorkflowStartNodeModelPosition
# Pydantic will attempt to validate against each type in order
PermittedWorkflowStartNodeModelPosition = Union[PermittedPosition, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowStartNodeModelPosition
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowStartNodeModelPosition_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowStartNodeModelPosition
)


# Union type for PermittedWorkflowStartNodeModelEdgeOrder
# Pydantic will attempt to validate against each type in order
PermittedWorkflowStartNodeModelEdgeOrder = Union[List[str], Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowStartNodeModelEdgeOrder
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowStartNodeModelEdgeOrder_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowStartNodeModelEdgeOrder
)


class PermittedWorkflowStartNodeModel(BaseModel):
    """PermittedWorkflowStartNodeModel

    :param type: type
    :type type: PermittedWorkflowStartNodeModelType
    :param label: Human-readable label for the node used throughout the UI.
    :type label: PermittedWorkflowStartNodeModelLabel
    :param position: Position of the node in the workflow.
    :type position: PermittedWorkflowStartNodeModelPosition
    :param edge_order: The ids of outgoing edges in the order they should be evaluated.
    :type edge_order: PermittedWorkflowStartNodeModelEdgeOrder
    """

    type: PermittedWorkflowStartNodeModelType = Field(default="start")
    label: Optional[PermittedWorkflowStartNodeModelLabel] = Field(
        description="Human-readable label for the node used throughout the UI."
    )
    position: PermittedWorkflowStartNodeModelPosition = Field(
        description="Position of the node in the workflow."
    )
    edge_order: PermittedWorkflowStartNodeModelEdgeOrder = Field(
        description="The ids of outgoing edges in the order they should be evaluated."
    )
