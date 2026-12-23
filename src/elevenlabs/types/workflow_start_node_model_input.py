from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .position_input import PositionInput

WorkflowStartNodeModelInputType = typing.Union[typing.Literal["start"], typing.Any]


class WorkflowStartNodeModelInput(BaseModel):
    """WorkflowStartNodeModelInput

    :param type: type, defaults to None
    :type type: WorkflowStartNodeModelInputType, optional
    :param label: Human-readable label for the node used throughout the UI., defaults to None
    :type label: str, optional
    :param position: position, defaults to None
    :type position: PositionInput, optional
    :param edge_order: The ids of outgoing edges in the order they should be evaluated., defaults to None
    :type edge_order: List[str], optional
    """

    type: Optional[WorkflowStartNodeModelInputType] = Field(default=None)
    label: Optional[str] = Field(
        default=None,
        description="Human-readable label for the node used throughout the UI.",
    )
    position: Optional[PositionInput] = Field(default=None)
    edge_order: Optional[List[str]] = Field(
        default=None,
        description="The ids of outgoing edges in the order they should be evaluated.",
    )
