from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import TYPE_CHECKING
from typing import Literal
from .utils.base_model import BaseModel
from .workflow_tool_edge_step_model import WorkflowToolEdgeStepModel
from .workflow_tool_nested_tools_step_model_output import (
    WorkflowToolNestedToolsStepModelOutput,
)
from .workflow_tool_max_iterations_exceeded_step_model import (
    WorkflowToolMaxIterationsExceededStepModel,
)


# fernMode variant type for a shared-component member of WorkflowToolResponseModelOutputStepsItem
class WorkflowToolResponseModelOutputStepsItem_Edge(WorkflowToolEdgeStepModel):
    type: Literal["edge"] = Field(default="edge")


# fernMode variant type for a shared-component member of WorkflowToolResponseModelOutputStepsItem
class WorkflowToolResponseModelOutputStepsItem_NestedTools(
    WorkflowToolNestedToolsStepModelOutput
):
    type: Literal["nested_tools"] = Field(default="nested_tools")


# fernMode variant type for a shared-component member of WorkflowToolResponseModelOutputStepsItem
class WorkflowToolResponseModelOutputStepsItem_MaxIterationsExceeded(
    WorkflowToolMaxIterationsExceededStepModel
):
    type: Literal["max_iterations_exceeded"] = Field(default="max_iterations_exceeded")


# Union type for WorkflowToolResponseModelOutputStepsItem
# Pydantic selects the member by the value of its "type" field
WorkflowToolResponseModelOutputStepsItem = Annotated[
    Union[
        WorkflowToolResponseModelOutputStepsItem_Edge,
        WorkflowToolResponseModelOutputStepsItem_NestedTools,
        WorkflowToolResponseModelOutputStepsItem_MaxIterationsExceeded,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of WorkflowToolResponseModelOutputStepsItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

WorkflowToolResponseModelOutputStepsItem_adapter: TypeAdapter[Any] = TypeAdapter(
    WorkflowToolResponseModelOutputStepsItem
)


class WorkflowToolResponseModelOutput(BaseModel):
    """A common model for workflow tool responses.

    :param steps: steps, defaults to None
    :type steps: List[WorkflowToolResponseModelOutputStepsItem], optional
    """

    steps: Optional[List[WorkflowToolResponseModelOutputStepsItem]] = Field(
        default=None
    )


# Note: This model has circular dependencies with: workflow_tool_nested_tools_step_model_output
# Forward references will be resolved when model_rebuild() is called from models/__init__.py


from . import _complete_models

_complete_models(
    WorkflowToolResponseModelOutput,
    WorkflowToolResponseModelOutputStepsItem_Edge,
    WorkflowToolResponseModelOutputStepsItem_NestedTools,
    WorkflowToolResponseModelOutputStepsItem_MaxIterationsExceeded,
)
