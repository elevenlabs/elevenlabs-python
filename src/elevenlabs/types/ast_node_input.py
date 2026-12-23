from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import TYPE_CHECKING
from typing import Literal
from pydantic import Field
from .ast_string_node_input import AstStringNodeInput
from .ast_number_node_input import AstNumberNodeInput
from .ast_boolean_node_input import AstBooleanNodeInput
from .ast_null_node_input import AstNullNodeInput
from .astllm_node_input import AstllmNodeInput, AstllmNodeInput_adapter
from .astllm_node_input import AstllmNodeInput1
from .astllm_node_input import AstllmNodeInput2
from .ast_dynamic_variable_node_input import AstDynamicVariableNodeInput
from .ast_or_operator_node_input import AstOrOperatorNodeInput
from .ast_and_operator_node_input import AstAndOperatorNodeInput
from .ast_equals_operator_node_input import AstEqualsOperatorNodeInput
from .ast_not_equals_operator_node_input import AstNotEqualsOperatorNodeInput
from .ast_greater_than_operator_node_input import AstGreaterThanOperatorNodeInput
from .ast_less_than_operator_node_input import AstLessThanOperatorNodeInput
from .ast_greater_than_or_equals_operator_node_input import (
    AstGreaterThanOrEqualsOperatorNodeInput,
)
from .ast_less_than_or_equals_operator_node_input import (
    AstLessThanOrEqualsOperatorNodeInput,
)
from .ast_addition_operator_node_input import AstAdditionOperatorNodeInput
from .ast_subtraction_operator_node_input import AstSubtractionOperatorNodeInput
from .ast_multiplication_operator_node_input import AstMultiplicationOperatorNodeInput
from .ast_division_operator_node_input import AstDivisionOperatorNodeInput
from .ast_conditional_operator_node_input import AstConditionalOperatorNodeInput


# fernMode variant type for a shared-component member of AstNodeInput
class AstNodeInput_StringLiteral(AstStringNodeInput):
    type: Literal["string_literal"] = Field(default="string_literal")


# fernMode variant type for a shared-component member of AstNodeInput
class AstNodeInput_NumberLiteral(AstNumberNodeInput):
    type: Literal["number_literal"] = Field(default="number_literal")


# fernMode variant type for a shared-component member of AstNodeInput
class AstNodeInput_BooleanLiteral(AstBooleanNodeInput):
    type: Literal["boolean_literal"] = Field(default="boolean_literal")


# fernMode variant type for a shared-component member of AstNodeInput
class AstNodeInput_NullLiteral(AstNullNodeInput):
    type: Literal["null_literal"] = Field(default="null_literal")


# fernMode variant type for a shared-component member of AstNodeInput
class AstNodeInput_DynamicVariable(AstDynamicVariableNodeInput):
    type: Literal["dynamic_variable"] = Field(default="dynamic_variable")


# fernMode variant type for a shared-component member of AstNodeInput
class AstNodeInput_OrOperator(AstOrOperatorNodeInput):
    type: Literal["or_operator"] = Field(default="or_operator")


# fernMode variant type for a shared-component member of AstNodeInput
class AstNodeInput_AndOperator(AstAndOperatorNodeInput):
    type: Literal["and_operator"] = Field(default="and_operator")


# fernMode variant type for a shared-component member of AstNodeInput
class AstNodeInput_EqOperator(AstEqualsOperatorNodeInput):
    type: Literal["eq_operator"] = Field(default="eq_operator")


# fernMode variant type for a shared-component member of AstNodeInput
class AstNodeInput_NeqOperator(AstNotEqualsOperatorNodeInput):
    type: Literal["neq_operator"] = Field(default="neq_operator")


# fernMode variant type for a shared-component member of AstNodeInput
class AstNodeInput_GtOperator(AstGreaterThanOperatorNodeInput):
    type: Literal["gt_operator"] = Field(default="gt_operator")


# fernMode variant type for a shared-component member of AstNodeInput
class AstNodeInput_LtOperator(AstLessThanOperatorNodeInput):
    type: Literal["lt_operator"] = Field(default="lt_operator")


# fernMode variant type for a shared-component member of AstNodeInput
class AstNodeInput_GteOperator(AstGreaterThanOrEqualsOperatorNodeInput):
    type: Literal["gte_operator"] = Field(default="gte_operator")


# fernMode variant type for a shared-component member of AstNodeInput
class AstNodeInput_LteOperator(AstLessThanOrEqualsOperatorNodeInput):
    type: Literal["lte_operator"] = Field(default="lte_operator")


# fernMode variant type for a shared-component member of AstNodeInput
class AstNodeInput_AddOperator(AstAdditionOperatorNodeInput):
    type: Literal["add_operator"] = Field(default="add_operator")


# fernMode variant type for a shared-component member of AstNodeInput
class AstNodeInput_SubOperator(AstSubtractionOperatorNodeInput):
    type: Literal["sub_operator"] = Field(default="sub_operator")


# fernMode variant type for a shared-component member of AstNodeInput
class AstNodeInput_MulOperator(AstMultiplicationOperatorNodeInput):
    type: Literal["mul_operator"] = Field(default="mul_operator")


# fernMode variant type for a shared-component member of AstNodeInput
class AstNodeInput_DivOperator(AstDivisionOperatorNodeInput):
    type: Literal["div_operator"] = Field(default="div_operator")


# fernMode variant type for a shared-component member of AstNodeInput
class AstNodeInput_ConditionalOperator(AstConditionalOperatorNodeInput):
    type: Literal["conditional_operator"] = Field(default="conditional_operator")


# Union type for AstNodeInput
# Pydantic will attempt to validate against each type in order
AstNodeInput = Union[
    AstNodeInput_StringLiteral,
    AstNodeInput_NumberLiteral,
    AstNodeInput_BooleanLiteral,
    AstNodeInput_NullLiteral,
    AstllmNodeInput1,
    AstllmNodeInput2,
    AstNodeInput_DynamicVariable,
    AstNodeInput_OrOperator,
    AstNodeInput_AndOperator,
    AstNodeInput_EqOperator,
    AstNodeInput_NeqOperator,
    AstNodeInput_GtOperator,
    AstNodeInput_LtOperator,
    AstNodeInput_GteOperator,
    AstNodeInput_LteOperator,
    AstNodeInput_AddOperator,
    AstNodeInput_SubOperator,
    AstNodeInput_MulOperator,
    AstNodeInput_DivOperator,
    AstNodeInput_ConditionalOperator,
]
# TypeAdapter for runtime validation of AstNodeInput
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AstNodeInput_adapter: TypeAdapter[Any] = TypeAdapter(AstNodeInput)


from . import _complete_models

_complete_models(
    AstNodeInput_StringLiteral,
    AstNodeInput_NumberLiteral,
    AstNodeInput_BooleanLiteral,
    AstNodeInput_NullLiteral,
    AstNodeInput_DynamicVariable,
    AstNodeInput_OrOperator,
    AstNodeInput_AndOperator,
    AstNodeInput_EqOperator,
    AstNodeInput_NeqOperator,
    AstNodeInput_GtOperator,
    AstNodeInput_LtOperator,
    AstNodeInput_GteOperator,
    AstNodeInput_LteOperator,
    AstNodeInput_AddOperator,
    AstNodeInput_SubOperator,
    AstNodeInput_MulOperator,
    AstNodeInput_DivOperator,
    AstNodeInput_ConditionalOperator,
)
