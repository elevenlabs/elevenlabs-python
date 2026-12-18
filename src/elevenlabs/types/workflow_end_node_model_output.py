from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .position_output import PositionOutput
from .workflow_end_node_outcome import WorkflowEndNodeOutcome

WorkflowEndNodeModelOutputType = typing.Union[typing.Literal["end"], typing.Any]


class WorkflowEndNodeModelOutput(BaseModel):
    """WorkflowEndNodeModelOutput

    :param type: type
    :type type: WorkflowEndNodeModelOutputType
    :param label: Human-readable label for the node used throughout the UI.
    :type label: str
    :param position: position
    :type position: PositionOutput
    :param edge_order: The ids of outgoing edges in the order they should be evaluated.
    :type edge_order: List[str]
    :param outcome: Whether reaching an End node completes successfully or fails.
    :type outcome: WorkflowEndNodeOutcome
    """

    type: WorkflowEndNodeModelOutputType = Field(default="end")
    label: Optional[str] = Field(
        description="Human-readable label for the node used throughout the UI."
    )
    position: PositionOutput
    edge_order: List[str] = Field(
        description="The ids of outgoing edges in the order they should be evaluated."
    )
    outcome: WorkflowEndNodeOutcome = Field(
        description="Whether reaching an End node completes successfully or fails."
    )
