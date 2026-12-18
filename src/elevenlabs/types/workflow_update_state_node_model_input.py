from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .position_input import PositionInput
from .workflow_state_update_input import WorkflowStateUpdateInput

WorkflowUpdateStateNodeModelInputType = typing.Union[
    typing.Literal["update_state"], typing.Any
]


class WorkflowUpdateStateNodeModelInput(BaseModel):
    """WorkflowUpdateStateNodeModelInput

    :param type: type, defaults to None
    :type type: WorkflowUpdateStateNodeModelInputType, optional
    :param label: Human-readable label for the node used throughout the UI.
    :type label: str
    :param position: position, defaults to None
    :type position: PositionInput, optional
    :param edge_order: The ids of outgoing edges in the order they should be evaluated., defaults to None
    :type edge_order: List[str], optional
    :param updates: State updates applied when the workflow reaches this node. A node accepts at most 50 updates.
    :type updates: List[WorkflowStateUpdateInput]
    """

    type: Optional[WorkflowUpdateStateNodeModelInputType] = Field(default=None)
    label: Optional[str] = Field(
        description="Human-readable label for the node used throughout the UI."
    )
    position: Optional[PositionInput] = Field(default=None)
    edge_order: Optional[List[str]] = Field(
        default=None,
        description="The ids of outgoing edges in the order they should be evaluated.",
    )
    updates: List[WorkflowStateUpdateInput] = Field(
        description="State updates applied when the workflow reaches this node. A node accepts at most 50 updates."
    )
