from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .position_output import PositionOutput

WorkflowStartProcedureNodeModelOutputType = typing.Union[
    typing.Literal["start_procedure"], typing.Any
]


class WorkflowStartProcedureNodeModelOutput(BaseModel):
    """Starts one procedure when the workflow reaches it. A freeform procedure is injected and traversal continues along the node's outgoing edges in the same turn. A structured procedure transfers into its compiled island with this node as the return node; when it ends, the workflow runner hosts this node and evaluates its outgoing edges.

    :param type: type
    :type type: WorkflowStartProcedureNodeModelOutputType
    :param label: Human-readable label for the node used throughout the UI.
    :type label: str
    :param position: position
    :type position: PositionOutput
    :param edge_order: The ids of outgoing edges in the order they should be evaluated.
    :type edge_order: List[str]
    :param procedure_id: ID of the procedure to start when the workflow reaches this node.
    :type procedure_id: str
    """

    type: WorkflowStartProcedureNodeModelOutputType = Field(default="start_procedure")
    label: Optional[str] = Field(
        description="Human-readable label for the node used throughout the UI."
    )
    position: PositionOutput
    edge_order: List[str] = Field(
        description="The ids of outgoing edges in the order they should be evaluated."
    )
    procedure_id: str = Field(
        description="ID of the procedure to start when the workflow reaches this node."
    )
