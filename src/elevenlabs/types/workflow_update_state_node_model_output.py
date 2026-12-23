from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .position_output import PositionOutput
from .workflow_state_update_output import WorkflowStateUpdateOutput

WorkflowUpdateStateNodeModelOutputType = typing.Union[
    typing.Literal["update_state"], typing.Any
]


class WorkflowUpdateStateNodeModelOutput(BaseModel):
    """WorkflowUpdateStateNodeModelOutput

    :param type: type
    :type type: WorkflowUpdateStateNodeModelOutputType
    :param label: Human-readable label for the node used throughout the UI.
    :type label: str
    :param position: position
    :type position: PositionOutput
    :param edge_order: The ids of outgoing edges in the order they should be evaluated.
    :type edge_order: List[str]
    :param updates: State updates applied when the workflow reaches this node. A node accepts at most 50 updates.
    :type updates: List[WorkflowStateUpdateOutput]
    """

    type: WorkflowUpdateStateNodeModelOutputType = Field(default="update_state")
    label: Optional[str] = Field(
        description="Human-readable label for the node used throughout the UI."
    )
    position: PositionOutput
    edge_order: List[str] = Field(
        description="The ids of outgoing edges in the order they should be evaluated."
    )
    updates: List[WorkflowStateUpdateOutput] = Field(
        description="State updates applied when the workflow reaches this node. A node accepts at most 50 updates."
    )
