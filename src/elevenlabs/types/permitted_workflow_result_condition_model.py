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

# Union type for PermittedWorkflowResultConditionModelLabel
# Pydantic will attempt to validate against each type in order
PermittedWorkflowResultConditionModelLabel = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowResultConditionModelLabel
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowResultConditionModelLabel_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowResultConditionModelLabel
)


PermittedWorkflowResultConditionModelType = typing.Union[
    typing.Literal["result"], typing.Any
]

# Union type for PermittedWorkflowResultConditionModelSuccessful
# Pydantic will attempt to validate against each type in order
PermittedWorkflowResultConditionModelSuccessful = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowResultConditionModelSuccessful
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowResultConditionModelSuccessful_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowResultConditionModelSuccessful
)


class PermittedWorkflowResultConditionModel(BaseModel):
    """PermittedWorkflowResultConditionModel

    :param label: Optional human-readable label for the condition used throughout the UI.
    :type label: PermittedWorkflowResultConditionModelLabel
    :param type: type
    :type type: PermittedWorkflowResultConditionModelType
    :param successful: Whether all tools in the previously executed tool node were executed successfully.
    :type successful: PermittedWorkflowResultConditionModelSuccessful
    """

    label: Optional[PermittedWorkflowResultConditionModelLabel] = Field(
        description="Optional human-readable label for the condition used throughout the UI."
    )
    type: PermittedWorkflowResultConditionModelType = Field(default="result")
    successful: PermittedWorkflowResultConditionModelSuccessful = Field(
        description="Whether all tools in the previously executed tool node were executed successfully."
    )
