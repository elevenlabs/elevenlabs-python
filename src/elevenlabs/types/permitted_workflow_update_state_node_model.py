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
from .permitted_state_update import PermittedStateUpdate

PermittedWorkflowUpdateStateNodeModelType = typing.Union[
    typing.Literal["update_state"], typing.Any
]

# Union type for PermittedWorkflowUpdateStateNodeModelLabel
# Pydantic will attempt to validate against each type in order
PermittedWorkflowUpdateStateNodeModelLabel = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowUpdateStateNodeModelLabel
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowUpdateStateNodeModelLabel_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowUpdateStateNodeModelLabel
)


# Union type for PermittedWorkflowUpdateStateNodeModelPosition
# Pydantic will attempt to validate against each type in order
PermittedWorkflowUpdateStateNodeModelPosition = Union[PermittedPosition, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowUpdateStateNodeModelPosition
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowUpdateStateNodeModelPosition_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowUpdateStateNodeModelPosition
)


# Union type for PermittedWorkflowUpdateStateNodeModelEdgeOrder
# Pydantic will attempt to validate against each type in order
PermittedWorkflowUpdateStateNodeModelEdgeOrder = Union[List[str], Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowUpdateStateNodeModelEdgeOrder
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowUpdateStateNodeModelEdgeOrder_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowUpdateStateNodeModelEdgeOrder
)


# Union type for PermittedWorkflowUpdateStateNodeModelUpdates
# Pydantic will attempt to validate against each type in order
PermittedWorkflowUpdateStateNodeModelUpdates = Union[
    List[PermittedStateUpdate], Withheld
]
# TypeAdapter for runtime validation of PermittedWorkflowUpdateStateNodeModelUpdates
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowUpdateStateNodeModelUpdates_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowUpdateStateNodeModelUpdates
)


class PermittedWorkflowUpdateStateNodeModel(BaseModel):
    """PermittedWorkflowUpdateStateNodeModel

    :param type: type
    :type type: PermittedWorkflowUpdateStateNodeModelType
    :param label: Human-readable label for the node used throughout the UI.
    :type label: PermittedWorkflowUpdateStateNodeModelLabel
    :param position: Position of the node in the workflow.
    :type position: PermittedWorkflowUpdateStateNodeModelPosition
    :param edge_order: The ids of outgoing edges in the order they should be evaluated.
    :type edge_order: PermittedWorkflowUpdateStateNodeModelEdgeOrder
    :param updates: List of state updates to apply.
    :type updates: PermittedWorkflowUpdateStateNodeModelUpdates
    """

    type: PermittedWorkflowUpdateStateNodeModelType = Field(default="update_state")
    label: Optional[PermittedWorkflowUpdateStateNodeModelLabel] = Field(
        description="Human-readable label for the node used throughout the UI."
    )
    position: PermittedWorkflowUpdateStateNodeModelPosition = Field(
        description="Position of the node in the workflow."
    )
    edge_order: PermittedWorkflowUpdateStateNodeModelEdgeOrder = Field(
        description="The ids of outgoing edges in the order they should be evaluated."
    )
    updates: PermittedWorkflowUpdateStateNodeModelUpdates = Field(
        description="List of state updates to apply."
    )
