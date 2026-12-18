from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .position_output import PositionOutput

WorkflowStartNodeModelOutputType = typing.Union[typing.Literal["start"], typing.Any]


class WorkflowStartNodeModelOutput(BaseModel):
    """WorkflowStartNodeModelOutput

    :param type: type
    :type type: WorkflowStartNodeModelOutputType
    :param label: Human-readable label for the node used throughout the UI.
    :type label: str
    :param position: position
    :type position: PositionOutput
    :param edge_order: The ids of outgoing edges in the order they should be evaluated.
    :type edge_order: List[str]
    """

    type: WorkflowStartNodeModelOutputType = Field(default="start")
    label: Optional[str] = Field(
        description="Human-readable label for the node used throughout the UI."
    )
    position: PositionOutput
    edge_order: List[str] = Field(
        description="The ids of outgoing edges in the order they should be evaluated."
    )
