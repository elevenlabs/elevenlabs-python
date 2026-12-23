from __future__ import annotations
import typing
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .analysis_llm import AnalysisLlm
from .binary_scoring import BinaryScoring
from .numeric_uniform_scoring import NumericUniformScoring

UserEvaluationAnalysisItemSource = typing.Union[typing.Literal["user"], typing.Any]

UserEvaluationAnalysisItemKind = typing.Union[typing.Literal["evaluation"], typing.Any]


# fernMode variant type for a shared-component member of UserEvaluationAnalysisItemScoring
class UserEvaluationAnalysisItemScoring_Binary(BinaryScoring):
    mode: Literal["binary"] = Field(default="binary")


# fernMode variant type for a shared-component member of UserEvaluationAnalysisItemScoring
class UserEvaluationAnalysisItemScoring_NumericUniform(NumericUniformScoring):
    mode: Literal["numeric_uniform"] = Field(default="numeric_uniform")


# Union type for UserEvaluationAnalysisItemScoring
# Pydantic selects the member by the value of its "mode" field
UserEvaluationAnalysisItemScoring = Annotated[
    Union[
        UserEvaluationAnalysisItemScoring_Binary,
        UserEvaluationAnalysisItemScoring_NumericUniform,
    ],
    Field(discriminator="mode"),
]
# TypeAdapter for runtime validation of UserEvaluationAnalysisItemScoring
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

UserEvaluationAnalysisItemScoring_adapter: TypeAdapter[Any] = TypeAdapter(
    UserEvaluationAnalysisItemScoring
)


class UserEvaluationAnalysisItem(BaseModel):
    """UserEvaluationAnalysisItem

    :param name: name
    :type name: str
    :param source: source, defaults to None
    :type source: UserEvaluationAnalysisItemSource, optional
    :param llm: LLM to use for this item. If unset, the attaching agent's analysis_llm default is used., defaults to None
    :type llm: AnalysisLlm, optional
    :param kind: kind, defaults to None
    :type kind: UserEvaluationAnalysisItemKind, optional
    :param conversation_goal_prompt: The prompt used to evaluate the conversation.
    :type conversation_goal_prompt: str
    :param use_knowledge_base: Whether the attaching agent's knowledge base is used when evaluating this criterion., defaults to None
    :type use_knowledge_base: bool, optional
    :param scoring: How this criterion is scored (binary or numeric_uniform)., defaults to None
    :type scoring: UserEvaluationAnalysisItemScoring, optional
    """

    name: str
    source: Optional[UserEvaluationAnalysisItemSource] = Field(default=None)
    llm: Optional[AnalysisLlm] = Field(
        default=None,
        description="LLM to use for this item. If unset, the attaching agent's analysis_llm default is used.",
    )
    kind: Optional[UserEvaluationAnalysisItemKind] = Field(default=None)
    conversation_goal_prompt: str = Field(
        description="The prompt used to evaluate the conversation."
    )
    use_knowledge_base: Optional[bool] = Field(
        default=None,
        description="Whether the attaching agent's knowledge base is used when evaluating this criterion.",
    )
    scoring: Optional[UserEvaluationAnalysisItemScoring] = Field(
        default=None,
        description="How this criterion is scored (binary or numeric_uniform).",
    )
