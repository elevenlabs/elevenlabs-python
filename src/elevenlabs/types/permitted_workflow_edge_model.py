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
from .withheld import Withheld
from .permitted_workflow_unconditional_model import PermittedWorkflowUnconditionalModel
from .permitted_workflow_llm_condition_model import PermittedWorkflowLlmConditionModel
from .permitted_workflow_result_condition_model import (
    PermittedWorkflowResultConditionModel,
)
from .permitted_workflow_expression_condition_model import (
    PermittedWorkflowExpressionConditionModel,
)
from .permitted_position import PermittedPosition

# Union type for PermittedWorkflowEdgeModelSource
# Pydantic will attempt to validate against each type in order
PermittedWorkflowEdgeModelSource = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowEdgeModelSource
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowEdgeModelSource_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowEdgeModelSource
)


# Union type for PermittedWorkflowEdgeModelTarget
# Pydantic will attempt to validate against each type in order
PermittedWorkflowEdgeModelTarget = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowEdgeModelTarget
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowEdgeModelTarget_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowEdgeModelTarget
)


# fernMode variant type for a shared-component member of ForwardCondition1
class ForwardCondition1_Unconditional(PermittedWorkflowUnconditionalModel):
    type: Literal["unconditional"] = Field(default="unconditional")


# fernMode variant type for a shared-component member of ForwardCondition1
class ForwardCondition1_Llm(PermittedWorkflowLlmConditionModel):
    type: Literal["llm"] = Field(default="llm")


# fernMode variant type for a shared-component member of ForwardCondition1
class ForwardCondition1_Result(PermittedWorkflowResultConditionModel):
    type: Literal["result"] = Field(default="result")


# fernMode variant type for a shared-component member of ForwardCondition1
class ForwardCondition1_Expression(PermittedWorkflowExpressionConditionModel):
    type: Literal["expression"] = Field(default="expression")


# Union type for ForwardCondition1
# Pydantic selects the member by the value of its "type" field
ForwardCondition1 = Annotated[
    Union[
        ForwardCondition1_Unconditional,
        ForwardCondition1_Llm,
        ForwardCondition1_Result,
        ForwardCondition1_Expression,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ForwardCondition1
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ForwardCondition1_adapter: TypeAdapter[Any] = TypeAdapter(ForwardCondition1)


# Union type for PermittedWorkflowEdgeModelForwardCondition
# Pydantic will attempt to validate against each type in order
PermittedWorkflowEdgeModelForwardCondition = Union[
    PermittedWorkflowUnconditionalModel,
    PermittedWorkflowLlmConditionModel,
    PermittedWorkflowResultConditionModel,
    PermittedWorkflowExpressionConditionModel,
    Withheld,
]
# TypeAdapter for runtime validation of PermittedWorkflowEdgeModelForwardCondition
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowEdgeModelForwardCondition_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowEdgeModelForwardCondition
)


# fernMode variant type for a shared-component member of BackwardCondition1
class BackwardCondition1_Unconditional(PermittedWorkflowUnconditionalModel):
    type: Literal["unconditional"] = Field(default="unconditional")


# fernMode variant type for a shared-component member of BackwardCondition1
class BackwardCondition1_Llm(PermittedWorkflowLlmConditionModel):
    type: Literal["llm"] = Field(default="llm")


# fernMode variant type for a shared-component member of BackwardCondition1
class BackwardCondition1_Result(PermittedWorkflowResultConditionModel):
    type: Literal["result"] = Field(default="result")


# fernMode variant type for a shared-component member of BackwardCondition1
class BackwardCondition1_Expression(PermittedWorkflowExpressionConditionModel):
    type: Literal["expression"] = Field(default="expression")


# Union type for BackwardCondition1
# Pydantic selects the member by the value of its "type" field
BackwardCondition1 = Annotated[
    Union[
        BackwardCondition1_Unconditional,
        BackwardCondition1_Llm,
        BackwardCondition1_Result,
        BackwardCondition1_Expression,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of BackwardCondition1
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

BackwardCondition1_adapter: TypeAdapter[Any] = TypeAdapter(BackwardCondition1)


# Union type for PermittedWorkflowEdgeModelBackwardCondition
# Pydantic will attempt to validate against each type in order
PermittedWorkflowEdgeModelBackwardCondition = Union[
    PermittedWorkflowUnconditionalModel,
    PermittedWorkflowLlmConditionModel,
    PermittedWorkflowResultConditionModel,
    PermittedWorkflowExpressionConditionModel,
    Withheld,
]
# TypeAdapter for runtime validation of PermittedWorkflowEdgeModelBackwardCondition
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowEdgeModelBackwardCondition_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowEdgeModelBackwardCondition
)


# Union type for PermittedWorkflowEdgeModelReroutes
# Pydantic will attempt to validate against each type in order
PermittedWorkflowEdgeModelReroutes = Union[List[PermittedPosition], Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowEdgeModelReroutes
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowEdgeModelReroutes_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowEdgeModelReroutes
)


class PermittedWorkflowEdgeModel(BaseModel):
    """PermittedWorkflowEdgeModel

    :param source: ID of the source node.
    :type source: PermittedWorkflowEdgeModelSource
    :param target: ID of the target node.
    :type target: PermittedWorkflowEdgeModelTarget
    :param forward_condition: Condition that must be met for the edge to be traversed in the forward direction (source to target).
    :type forward_condition: PermittedWorkflowEdgeModelForwardCondition
    :param backward_condition: Condition that must be met for the edge to be traversed in the backward direction (target to source).
    :type backward_condition: PermittedWorkflowEdgeModelBackwardCondition
    :param reroutes: Points the edge is routed through between its source and target, in order. Layout only, no effect on execution.
    :type reroutes: PermittedWorkflowEdgeModelReroutes
    """

    source: PermittedWorkflowEdgeModelSource = Field(
        description="ID of the source node."
    )
    target: PermittedWorkflowEdgeModelTarget = Field(
        description="ID of the target node."
    )
    forward_condition: Optional[PermittedWorkflowEdgeModelForwardCondition] = Field(
        description="Condition that must be met for the edge to be traversed in the forward direction (source to target)."
    )
    backward_condition: Optional[PermittedWorkflowEdgeModelBackwardCondition] = Field(
        description="Condition that must be met for the edge to be traversed in the backward direction (target to source)."
    )
    reroutes: PermittedWorkflowEdgeModelReroutes = Field(
        description="Points the edge is routed through between its source and target, in order. Layout only, no effect on execution."
    )
