from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .position_input import PositionInput

WorkflowStartProcedureNodeModelInputType = typing.Union[
    typing.Literal["start_procedure"], typing.Any
]


class WorkflowStartProcedureNodeModelInput(BaseModel):
    """Starts one procedure when the workflow reaches it. A freeform procedure is injected and traversal continues along the node's outgoing edges in the same turn. A structured procedure transfers into its compiled island with this node as the return node; when it ends, the workflow runner hosts this node and evaluates its outgoing edges.

    :param type: type, defaults to None
    :type type: WorkflowStartProcedureNodeModelInputType, optional
    :param label: Human-readable label for the node used throughout the UI., defaults to None
    :type label: str, optional
    :param position: position, defaults to None
    :type position: PositionInput, optional
    :param edge_order: The ids of outgoing edges in the order they should be evaluated., defaults to None
    :type edge_order: List[str], optional
    :param procedure_id: ID of the procedure to start when the workflow reaches this node.
    :type procedure_id: str
    """

    type: Optional[WorkflowStartProcedureNodeModelInputType] = Field(default=None)
    label: Optional[str] = Field(
        default=None,
        description="Human-readable label for the node used throughout the UI.",
    )
    position: Optional[PositionInput] = Field(default=None)
    edge_order: Optional[List[str]] = Field(
        default=None,
        description="The ids of outgoing edges in the order they should be evaluated.",
    )
    procedure_id: str = Field(
        description="ID of the procedure to start when the workflow reaches this node."
    )
