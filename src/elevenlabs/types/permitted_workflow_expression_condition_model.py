from __future__ import annotations
import typing
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .withheld import Withheld
from .ast_node_output import AstNodeOutput, AstNodeOutput_adapter
from .ast_string_node_output import AstStringNodeOutput
from .ast_number_node_output import AstNumberNodeOutput
from .ast_boolean_node_output import AstBooleanNodeOutput
from .ast_null_node_output import AstNullNodeOutput
from .astllm_node_output import AstllmNodeOutput
from .ast_dynamic_variable_node_output import AstDynamicVariableNodeOutput
from .ast_or_operator_node_output import AstOrOperatorNodeOutput
from .ast_and_operator_node_output import AstAndOperatorNodeOutput
from .ast_equals_operator_node_output import AstEqualsOperatorNodeOutput
from .ast_not_equals_operator_node_output import AstNotEqualsOperatorNodeOutput
from .ast_greater_than_operator_node_output import AstGreaterThanOperatorNodeOutput
from .ast_less_than_operator_node_output import AstLessThanOperatorNodeOutput
from .ast_greater_than_or_equals_operator_node_output import (
    AstGreaterThanOrEqualsOperatorNodeOutput,
)
from .ast_less_than_or_equals_operator_node_output import (
    AstLessThanOrEqualsOperatorNodeOutput,
)
from .ast_addition_operator_node_output import AstAdditionOperatorNodeOutput
from .ast_subtraction_operator_node_output import AstSubtractionOperatorNodeOutput
from .ast_multiplication_operator_node_output import AstMultiplicationOperatorNodeOutput
from .ast_division_operator_node_output import AstDivisionOperatorNodeOutput
from .ast_conditional_operator_node_output import AstConditionalOperatorNodeOutput

# Union type for PermittedWorkflowExpressionConditionModelLabel
# Pydantic will attempt to validate against each type in order
PermittedWorkflowExpressionConditionModelLabel = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowExpressionConditionModelLabel
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowExpressionConditionModelLabel_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowExpressionConditionModelLabel
)


PermittedWorkflowExpressionConditionModelType = typing.Union[
    typing.Literal["expression"], typing.Any
]

# Union type for PermittedWorkflowExpressionConditionModelExpression
# Pydantic will attempt to validate against each type in order
PermittedWorkflowExpressionConditionModelExpression = Union[
    AstStringNodeOutput,
    AstNumberNodeOutput,
    AstBooleanNodeOutput,
    AstNullNodeOutput,
    AstllmNodeOutput,
    AstDynamicVariableNodeOutput,
    AstOrOperatorNodeOutput,
    AstAndOperatorNodeOutput,
    AstEqualsOperatorNodeOutput,
    AstNotEqualsOperatorNodeOutput,
    AstGreaterThanOperatorNodeOutput,
    AstLessThanOperatorNodeOutput,
    AstGreaterThanOrEqualsOperatorNodeOutput,
    AstLessThanOrEqualsOperatorNodeOutput,
    AstAdditionOperatorNodeOutput,
    AstSubtractionOperatorNodeOutput,
    AstMultiplicationOperatorNodeOutput,
    AstDivisionOperatorNodeOutput,
    AstConditionalOperatorNodeOutput,
    Withheld,
]
# TypeAdapter for runtime validation of PermittedWorkflowExpressionConditionModelExpression
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowExpressionConditionModelExpression_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowExpressionConditionModelExpression)
)


class PermittedWorkflowExpressionConditionModel(BaseModel):
    """PermittedWorkflowExpressionConditionModel

    :param label: Optional human-readable label for the condition used throughout the UI.
    :type label: PermittedWorkflowExpressionConditionModelLabel
    :param type: type
    :type type: PermittedWorkflowExpressionConditionModelType
    :param expression: Expression to evaluate.
    :type expression: PermittedWorkflowExpressionConditionModelExpression
    """

    label: Optional[PermittedWorkflowExpressionConditionModelLabel] = Field(
        description="Optional human-readable label for the condition used throughout the UI."
    )
    type: PermittedWorkflowExpressionConditionModelType = Field(default="expression")
    expression: PermittedWorkflowExpressionConditionModelExpression = Field(
        description="Expression to evaluate."
    )
