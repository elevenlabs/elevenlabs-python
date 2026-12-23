from __future__ import annotations
import typing
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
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
from .withheld import Withheld

PermittedStateUpdateType = typing.Union[typing.Literal["dynamic_variable"], typing.Any]

# Union type for PermittedStateUpdateExpression
# Pydantic will attempt to validate against each type in order
PermittedStateUpdateExpression = Union[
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
# TypeAdapter for runtime validation of PermittedStateUpdateExpression
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedStateUpdateExpression_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedStateUpdateExpression
)


class PermittedStateUpdate(BaseModel):
    """PermittedStateUpdate

    :param type: type
    :type type: PermittedStateUpdateType
    :param variable_name: variable_name
    :type variable_name: str
    :param expression: expression
    :type expression: PermittedStateUpdateExpression
    :param required: When false, the LLM may omit the values this update relies on. The update is then skipped, leaving the existing state untouched.
    :type required: bool
    """

    type: PermittedStateUpdateType = Field(default="dynamic_variable")
    variable_name: str
    expression: PermittedStateUpdateExpression
    required: bool = Field(
        description="When false, the LLM may omit the values this update relies on. The update is then skipped, leaving the existing state untouched."
    )
