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

# Union type for PermittedWorkflowLlmConditionModelLabel
# Pydantic will attempt to validate against each type in order
PermittedWorkflowLlmConditionModelLabel = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowLlmConditionModelLabel
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowLlmConditionModelLabel_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowLlmConditionModelLabel
)


PermittedWorkflowLlmConditionModelType = typing.Union[typing.Literal["llm"], typing.Any]

# Union type for PermittedWorkflowLlmConditionModelCondition
# Pydantic will attempt to validate against each type in order
PermittedWorkflowLlmConditionModelCondition = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowLlmConditionModelCondition
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowLlmConditionModelCondition_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowLlmConditionModelCondition
)


class PermittedWorkflowLlmConditionModel(BaseModel):
    """PermittedWorkflowLlmConditionModel

    :param label: Optional human-readable label for the condition used throughout the UI.
    :type label: PermittedWorkflowLlmConditionModelLabel
    :param type: type
    :type type: PermittedWorkflowLlmConditionModelType
    :param condition: Condition to evaluate
    :type condition: PermittedWorkflowLlmConditionModelCondition
    """

    label: Optional[PermittedWorkflowLlmConditionModelLabel] = Field(
        description="Optional human-readable label for the condition used throughout the UI."
    )
    type: PermittedWorkflowLlmConditionModelType = Field(default="llm")
    condition: PermittedWorkflowLlmConditionModelCondition = Field(
        description="Condition to evaluate"
    )
