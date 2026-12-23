from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

ToolExecutionTaskSupport = typing.Union[
    typing.Literal["forbidden", "optional", "required"], typing.Any
]


class ToolExecution(BaseModel):
    """Execution-related properties for a tool (2025-11-25 only).

    :param task_support: task_support, defaults to None
    :type task_support: ToolExecutionTaskSupport, optional
    """

    task_support: Optional[ToolExecutionTaskSupport] = Field(
        validation_alias="taskSupport", serialization_alias="taskSupport", default=None
    )
