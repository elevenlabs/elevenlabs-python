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
from .position_output import PositionOutput
from .workflow_unconditional_model_output import WorkflowUnconditionalModelOutput
from .workflow_llm_condition_model_output import WorkflowLlmConditionModelOutput
from .workflow_result_condition_model_output import WorkflowResultConditionModelOutput
from .workflow_expression_condition_model_output import (
    WorkflowExpressionConditionModelOutput,
)


# fernMode variant type for a shared-component member of WorkflowEdgeModelOutputForwardCondition
class WorkflowEdgeModelOutputForwardCondition_Unconditional(
    WorkflowUnconditionalModelOutput
):
    type: Literal["unconditional"] = Field(default="unconditional")


# fernMode variant type for a shared-component member of WorkflowEdgeModelOutputForwardCondition
class WorkflowEdgeModelOutputForwardCondition_Llm(WorkflowLlmConditionModelOutput):
    type: Literal["llm"] = Field(default="llm")


# fernMode variant type for a shared-component member of WorkflowEdgeModelOutputForwardCondition
class WorkflowEdgeModelOutputForwardCondition_Result(
    WorkflowResultConditionModelOutput
):
    type: Literal["result"] = Field(default="result")


# fernMode variant type for a shared-component member of WorkflowEdgeModelOutputForwardCondition
class WorkflowEdgeModelOutputForwardCondition_Expression(
    WorkflowExpressionConditionModelOutput
):
    type: Literal["expression"] = Field(default="expression")


# Union type for WorkflowEdgeModelOutputForwardCondition
# Pydantic selects the member by the value of its "type" field
WorkflowEdgeModelOutputForwardCondition = Annotated[
    Union[
        WorkflowEdgeModelOutputForwardCondition_Unconditional,
        WorkflowEdgeModelOutputForwardCondition_Llm,
        WorkflowEdgeModelOutputForwardCondition_Result,
        WorkflowEdgeModelOutputForwardCondition_Expression,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of WorkflowEdgeModelOutputForwardCondition
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

WorkflowEdgeModelOutputForwardCondition_adapter: TypeAdapter[Any] = TypeAdapter(
    WorkflowEdgeModelOutputForwardCondition
)


# fernMode variant type for a shared-component member of WorkflowEdgeModelOutputBackwardCondition
class WorkflowEdgeModelOutputBackwardCondition_Unconditional(
    WorkflowUnconditionalModelOutput
):
    type: Literal["unconditional"] = Field(default="unconditional")


# fernMode variant type for a shared-component member of WorkflowEdgeModelOutputBackwardCondition
class WorkflowEdgeModelOutputBackwardCondition_Llm(WorkflowLlmConditionModelOutput):
    type: Literal["llm"] = Field(default="llm")


# fernMode variant type for a shared-component member of WorkflowEdgeModelOutputBackwardCondition
class WorkflowEdgeModelOutputBackwardCondition_Result(
    WorkflowResultConditionModelOutput
):
    type: Literal["result"] = Field(default="result")


# fernMode variant type for a shared-component member of WorkflowEdgeModelOutputBackwardCondition
class WorkflowEdgeModelOutputBackwardCondition_Expression(
    WorkflowExpressionConditionModelOutput
):
    type: Literal["expression"] = Field(default="expression")


# Union type for WorkflowEdgeModelOutputBackwardCondition
# Pydantic selects the member by the value of its "type" field
WorkflowEdgeModelOutputBackwardCondition = Annotated[
    Union[
        WorkflowEdgeModelOutputBackwardCondition_Unconditional,
        WorkflowEdgeModelOutputBackwardCondition_Llm,
        WorkflowEdgeModelOutputBackwardCondition_Result,
        WorkflowEdgeModelOutputBackwardCondition_Expression,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of WorkflowEdgeModelOutputBackwardCondition
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

WorkflowEdgeModelOutputBackwardCondition_adapter: TypeAdapter[Any] = TypeAdapter(
    WorkflowEdgeModelOutputBackwardCondition
)


class WorkflowEdgeModelOutput(BaseModel):
    """WorkflowEdgeModelOutput

    :param source: ID of the source node.
    :type source: str
    :param target: ID of the target node.
    :type target: str
    :param forward_condition: Condition that must be met for the edge to be traversed in the forward direction (source to target).
    :type forward_condition: WorkflowEdgeModelOutputForwardCondition
    :param backward_condition: Condition that must be met for the edge to be traversed in the backward direction (target to source).
    :type backward_condition: WorkflowEdgeModelOutputBackwardCondition
    :param reroutes: Points the edge is routed through between its source and target, in order. Layout only, no effect on execution.
    :type reroutes: List[PositionOutput]
    """

    source: str = Field(description="ID of the source node.")
    target: str = Field(description="ID of the target node.")
    forward_condition: Optional[WorkflowEdgeModelOutputForwardCondition] = Field(
        description="Condition that must be met for the edge to be traversed in the forward direction (source to target)."
    )
    backward_condition: Optional[WorkflowEdgeModelOutputBackwardCondition] = Field(
        description="Condition that must be met for the edge to be traversed in the backward direction (target to source)."
    )
    reroutes: List[PositionOutput] = Field(
        description="Points the edge is routed through between its source and target, in order. Layout only, no effect on execution."
    )
