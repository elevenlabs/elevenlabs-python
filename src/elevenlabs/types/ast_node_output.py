from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import TYPE_CHECKING
from typing import Literal
from pydantic import Field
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


# fernMode variant type for a shared-component member of AstNodeOutput
class AstNodeOutput_StringLiteral(AstStringNodeOutput):
    type: Literal["string_literal"] = Field(default="string_literal")


# fernMode variant type for a shared-component member of AstNodeOutput
class AstNodeOutput_NumberLiteral(AstNumberNodeOutput):
    type: Literal["number_literal"] = Field(default="number_literal")


# fernMode variant type for a shared-component member of AstNodeOutput
class AstNodeOutput_BooleanLiteral(AstBooleanNodeOutput):
    type: Literal["boolean_literal"] = Field(default="boolean_literal")


# fernMode variant type for a shared-component member of AstNodeOutput
class AstNodeOutput_NullLiteral(AstNullNodeOutput):
    type: Literal["null_literal"] = Field(default="null_literal")


# fernMode variant type for a shared-component member of AstNodeOutput
class AstNodeOutput_Llm(AstllmNodeOutput):
    type: Literal["llm"] = Field(default="llm")


# fernMode variant type for a shared-component member of AstNodeOutput
class AstNodeOutput_DynamicVariable(AstDynamicVariableNodeOutput):
    type: Literal["dynamic_variable"] = Field(default="dynamic_variable")


# fernMode variant type for a shared-component member of AstNodeOutput
class AstNodeOutput_OrOperator(AstOrOperatorNodeOutput):
    type: Literal["or_operator"] = Field(default="or_operator")


# fernMode variant type for a shared-component member of AstNodeOutput
class AstNodeOutput_AndOperator(AstAndOperatorNodeOutput):
    type: Literal["and_operator"] = Field(default="and_operator")


# fernMode variant type for a shared-component member of AstNodeOutput
class AstNodeOutput_EqOperator(AstEqualsOperatorNodeOutput):
    type: Literal["eq_operator"] = Field(default="eq_operator")


# fernMode variant type for a shared-component member of AstNodeOutput
class AstNodeOutput_NeqOperator(AstNotEqualsOperatorNodeOutput):
    type: Literal["neq_operator"] = Field(default="neq_operator")


# fernMode variant type for a shared-component member of AstNodeOutput
class AstNodeOutput_GtOperator(AstGreaterThanOperatorNodeOutput):
    type: Literal["gt_operator"] = Field(default="gt_operator")


# fernMode variant type for a shared-component member of AstNodeOutput
class AstNodeOutput_LtOperator(AstLessThanOperatorNodeOutput):
    type: Literal["lt_operator"] = Field(default="lt_operator")


# fernMode variant type for a shared-component member of AstNodeOutput
class AstNodeOutput_GteOperator(AstGreaterThanOrEqualsOperatorNodeOutput):
    type: Literal["gte_operator"] = Field(default="gte_operator")


# fernMode variant type for a shared-component member of AstNodeOutput
class AstNodeOutput_LteOperator(AstLessThanOrEqualsOperatorNodeOutput):
    type: Literal["lte_operator"] = Field(default="lte_operator")


# fernMode variant type for a shared-component member of AstNodeOutput
class AstNodeOutput_AddOperator(AstAdditionOperatorNodeOutput):
    type: Literal["add_operator"] = Field(default="add_operator")


# fernMode variant type for a shared-component member of AstNodeOutput
class AstNodeOutput_SubOperator(AstSubtractionOperatorNodeOutput):
    type: Literal["sub_operator"] = Field(default="sub_operator")


# fernMode variant type for a shared-component member of AstNodeOutput
class AstNodeOutput_MulOperator(AstMultiplicationOperatorNodeOutput):
    type: Literal["mul_operator"] = Field(default="mul_operator")


# fernMode variant type for a shared-component member of AstNodeOutput
class AstNodeOutput_DivOperator(AstDivisionOperatorNodeOutput):
    type: Literal["div_operator"] = Field(default="div_operator")


# fernMode variant type for a shared-component member of AstNodeOutput
class AstNodeOutput_ConditionalOperator(AstConditionalOperatorNodeOutput):
    type: Literal["conditional_operator"] = Field(default="conditional_operator")


# Union type for AstNodeOutput
# Pydantic selects the member by the value of its "type" field
AstNodeOutput = Annotated[
    Union[
        AstNodeOutput_StringLiteral,
        AstNodeOutput_NumberLiteral,
        AstNodeOutput_BooleanLiteral,
        AstNodeOutput_NullLiteral,
        AstNodeOutput_Llm,
        AstNodeOutput_DynamicVariable,
        AstNodeOutput_OrOperator,
        AstNodeOutput_AndOperator,
        AstNodeOutput_EqOperator,
        AstNodeOutput_NeqOperator,
        AstNodeOutput_GtOperator,
        AstNodeOutput_LtOperator,
        AstNodeOutput_GteOperator,
        AstNodeOutput_LteOperator,
        AstNodeOutput_AddOperator,
        AstNodeOutput_SubOperator,
        AstNodeOutput_MulOperator,
        AstNodeOutput_DivOperator,
        AstNodeOutput_ConditionalOperator,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of AstNodeOutput
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AstNodeOutput_adapter: TypeAdapter[Any] = TypeAdapter(AstNodeOutput)


from . import _complete_models

_complete_models(
    AstNodeOutput_StringLiteral,
    AstNodeOutput_NumberLiteral,
    AstNodeOutput_BooleanLiteral,
    AstNodeOutput_NullLiteral,
    AstNodeOutput_Llm,
    AstNodeOutput_DynamicVariable,
    AstNodeOutput_OrOperator,
    AstNodeOutput_AndOperator,
    AstNodeOutput_EqOperator,
    AstNodeOutput_NeqOperator,
    AstNodeOutput_GtOperator,
    AstNodeOutput_LtOperator,
    AstNodeOutput_GteOperator,
    AstNodeOutput_LteOperator,
    AstNodeOutput_AddOperator,
    AstNodeOutput_SubOperator,
    AstNodeOutput_MulOperator,
    AstNodeOutput_DivOperator,
    AstNodeOutput_ConditionalOperator,
)
