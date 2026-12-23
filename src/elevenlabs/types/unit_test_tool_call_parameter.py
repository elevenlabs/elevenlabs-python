from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .llm_parameter_evaluation_strategy import LlmParameterEvaluationStrategy
from .regex_parameter_evaluation_strategy import RegexParameterEvaluationStrategy
from .exact_parameter_evaluation_strategy import ExactParameterEvaluationStrategy
from .match_anything_parameter_evaluation_strategy import (
    MatchAnythingParameterEvaluationStrategy,
)


# fernMode variant type for a shared-component member of UnitTestToolCallParameterEval
class UnitTestToolCallParameterEval_Llm(LlmParameterEvaluationStrategy):
    type: Literal["llm"] = Field(default="llm")


# fernMode variant type for a shared-component member of UnitTestToolCallParameterEval
class UnitTestToolCallParameterEval_Regex(RegexParameterEvaluationStrategy):
    type: Literal["regex"] = Field(default="regex")


# fernMode variant type for a shared-component member of UnitTestToolCallParameterEval
class UnitTestToolCallParameterEval_Exact(ExactParameterEvaluationStrategy):
    type: Literal["exact"] = Field(default="exact")


# fernMode variant type for a shared-component member of UnitTestToolCallParameterEval
class UnitTestToolCallParameterEval_Anything(MatchAnythingParameterEvaluationStrategy):
    type: Literal["anything"] = Field(default="anything")


# Union type for UnitTestToolCallParameterEval
# Pydantic selects the member by the value of its "type" field
UnitTestToolCallParameterEval = Annotated[
    Union[
        UnitTestToolCallParameterEval_Llm,
        UnitTestToolCallParameterEval_Regex,
        UnitTestToolCallParameterEval_Exact,
        UnitTestToolCallParameterEval_Anything,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of UnitTestToolCallParameterEval
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

UnitTestToolCallParameterEval_adapter: TypeAdapter[Any] = TypeAdapter(
    UnitTestToolCallParameterEval
)


class UnitTestToolCallParameter(BaseModel):
    """UnitTestToolCallParameter

    :param eval: eval
    :type eval: UnitTestToolCallParameterEval
    :param path: path
    :type path: str
    """

    eval: UnitTestToolCallParameterEval
    path: str
