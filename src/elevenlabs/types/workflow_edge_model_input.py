from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .position_input import PositionInput
from .workflow_unconditional_model_input import WorkflowUnconditionalModelInput
from .workflow_llm_condition_model_input import WorkflowLlmConditionModelInput
from .workflow_result_condition_model_input import WorkflowResultConditionModelInput
from .workflow_expression_condition_model_input import (
    WorkflowExpressionConditionModelInput,
)


# fernMode variant type for a shared-component member of WorkflowEdgeModelInputForwardCondition
class WorkflowEdgeModelInputForwardCondition_Unconditional(
    WorkflowUnconditionalModelInput
):
    type: Literal["unconditional"] = Field(default="unconditional")


# fernMode variant type for a shared-component member of WorkflowEdgeModelInputForwardCondition
class WorkflowEdgeModelInputForwardCondition_Llm(WorkflowLlmConditionModelInput):
    type: Literal["llm"] = Field(default="llm")


# fernMode variant type for a shared-component member of WorkflowEdgeModelInputForwardCondition
class WorkflowEdgeModelInputForwardCondition_Result(WorkflowResultConditionModelInput):
    type: Literal["result"] = Field(default="result")


# fernMode variant type for a shared-component member of WorkflowEdgeModelInputForwardCondition
class WorkflowEdgeModelInputForwardCondition_Expression(
    WorkflowExpressionConditionModelInput
):
    type: Literal["expression"] = Field(default="expression")


# Union type for WorkflowEdgeModelInputForwardCondition
# Pydantic selects the member by the value of its "type" field
WorkflowEdgeModelInputForwardCondition = Annotated[
    Union[
        WorkflowEdgeModelInputForwardCondition_Unconditional,
        WorkflowEdgeModelInputForwardCondition_Llm,
        WorkflowEdgeModelInputForwardCondition_Result,
        WorkflowEdgeModelInputForwardCondition_Expression,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of WorkflowEdgeModelInputForwardCondition
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

WorkflowEdgeModelInputForwardCondition_adapter: TypeAdapter[Any] = TypeAdapter(
    WorkflowEdgeModelInputForwardCondition
)


# fernMode variant type for a shared-component member of WorkflowEdgeModelInputBackwardCondition
class WorkflowEdgeModelInputBackwardCondition_Unconditional(
    WorkflowUnconditionalModelInput
):
    type: Literal["unconditional"] = Field(default="unconditional")


# fernMode variant type for a shared-component member of WorkflowEdgeModelInputBackwardCondition
class WorkflowEdgeModelInputBackwardCondition_Llm(WorkflowLlmConditionModelInput):
    type: Literal["llm"] = Field(default="llm")


# fernMode variant type for a shared-component member of WorkflowEdgeModelInputBackwardCondition
class WorkflowEdgeModelInputBackwardCondition_Result(WorkflowResultConditionModelInput):
    type: Literal["result"] = Field(default="result")


# fernMode variant type for a shared-component member of WorkflowEdgeModelInputBackwardCondition
class WorkflowEdgeModelInputBackwardCondition_Expression(
    WorkflowExpressionConditionModelInput
):
    type: Literal["expression"] = Field(default="expression")


# Union type for WorkflowEdgeModelInputBackwardCondition
# Pydantic selects the member by the value of its "type" field
WorkflowEdgeModelInputBackwardCondition = Annotated[
    Union[
        WorkflowEdgeModelInputBackwardCondition_Unconditional,
        WorkflowEdgeModelInputBackwardCondition_Llm,
        WorkflowEdgeModelInputBackwardCondition_Result,
        WorkflowEdgeModelInputBackwardCondition_Expression,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of WorkflowEdgeModelInputBackwardCondition
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

WorkflowEdgeModelInputBackwardCondition_adapter: TypeAdapter[Any] = TypeAdapter(
    WorkflowEdgeModelInputBackwardCondition
)


class WorkflowEdgeModelInput(BaseModel):
    """WorkflowEdgeModelInput

    :param source: ID of the source node.
    :type source: str
    :param target: ID of the target node.
    :type target: str
    :param forward_condition: Condition that must be met for the edge to be traversed in the forward direction (source to target)., defaults to None
    :type forward_condition: WorkflowEdgeModelInputForwardCondition, optional
    :param backward_condition: Condition that must be met for the edge to be traversed in the backward direction (target to source)., defaults to None
    :type backward_condition: WorkflowEdgeModelInputBackwardCondition, optional
    :param reroutes: Points the edge is routed through between its source and target, in order. Layout only, no effect on execution., defaults to None
    :type reroutes: List[PositionInput], optional
    """

    source: str = Field(description="ID of the source node.")
    target: str = Field(description="ID of the target node.")
    forward_condition: Optional[WorkflowEdgeModelInputForwardCondition] = Field(
        default=None,
        description="Condition that must be met for the edge to be traversed in the forward direction (source to target).",
    )
    backward_condition: Optional[WorkflowEdgeModelInputBackwardCondition] = Field(
        default=None,
        description="Condition that must be met for the edge to be traversed in the backward direction (target to source).",
    )
    reroutes: Optional[List[PositionInput]] = Field(
        default=None,
        description="Points the edge is routed through between its source and target, in order. Layout only, no effect on execution.",
    )
