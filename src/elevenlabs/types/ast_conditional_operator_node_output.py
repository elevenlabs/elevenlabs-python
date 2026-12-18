from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import TYPE_CHECKING
from .utils.base_model import BaseModel
from .ast_string_node_output import AstStringNodeOutput
from .ast_number_node_output import AstNumberNodeOutput
from .ast_boolean_node_output import AstBooleanNodeOutput
from .ast_null_node_output import AstNullNodeOutput
from .astllm_node_output import AstllmNodeOutput
from .ast_dynamic_variable_node_output import AstDynamicVariableNodeOutput

if TYPE_CHECKING:
    from .ast_node_output import AstNodeOutput, AstNodeOutput_adapter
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
    from .ast_multiplication_operator_node_output import (
        AstMultiplicationOperatorNodeOutput,
    )
    from .ast_division_operator_node_output import AstDivisionOperatorNodeOutput

AstConditionalOperatorNodeOutputType = typing.Union[
    typing.Literal["conditional_operator"], typing.Any
]


class AstConditionalOperatorNodeOutput(BaseModel):
    """AstConditionalOperatorNodeOutput

    :param type: type
    :type type: AstConditionalOperatorNodeOutputType
    :param condition: condition
    :type condition: AstNodeOutput
    :param true_expression: true_expression
    :type true_expression: AstNodeOutput
    :param false_expression: false_expression
    :type false_expression: AstNodeOutput
    """

    type: AstConditionalOperatorNodeOutputType = Field(default="conditional_operator")
    condition: AstNodeOutput
    true_expression: AstNodeOutput = Field(
        validation_alias="trueExpression", serialization_alias="trueExpression"
    )
    false_expression: AstNodeOutput = Field(
        validation_alias="falseExpression", serialization_alias="falseExpression"
    )


# Note: This model has circular dependencies with: ast_node_output
# Forward references will be resolved when model_rebuild() is called from models/__init__.py


from . import _complete_models

_complete_models(AstConditionalOperatorNodeOutput)
