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

# Union type for PermittedWorkflowUnconditionalModelLabel
# Pydantic will attempt to validate against each type in order
PermittedWorkflowUnconditionalModelLabel = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowUnconditionalModelLabel
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowUnconditionalModelLabel_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowUnconditionalModelLabel
)


PermittedWorkflowUnconditionalModelType = typing.Union[
    typing.Literal["unconditional"], typing.Any
]


class PermittedWorkflowUnconditionalModel(BaseModel):
    """PermittedWorkflowUnconditionalModel

    :param label: Optional human-readable label for the condition used throughout the UI.
    :type label: PermittedWorkflowUnconditionalModelLabel
    :param type: type
    :type type: PermittedWorkflowUnconditionalModelType
    """

    label: Optional[PermittedWorkflowUnconditionalModelLabel] = Field(
        description="Optional human-readable label for the condition used throughout the UI."
    )
    type: PermittedWorkflowUnconditionalModelType = Field(default="unconditional")
