from __future__ import annotations
import typing
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .utils.base_model import BaseModel
from .end_procedure_completion_behavior import EndProcedureCompletionBehavior
from .procedure_version_ref import ProcedureVersionRef
from .procedure_draft_ref import ProcedureDraftRef

EndProcedureToolConfigSystemToolType = typing.Union[
    typing.Literal["end_procedure"], typing.Any
]

# Union type for EndProcedureToolConfigProceduresValue
# Pydantic will attempt to validate against each type in order
EndProcedureToolConfigProceduresValue = Union[ProcedureVersionRef, ProcedureDraftRef]
# TypeAdapter for runtime validation of EndProcedureToolConfigProceduresValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

EndProcedureToolConfigProceduresValue_adapter: TypeAdapter[Any] = TypeAdapter(
    EndProcedureToolConfigProceduresValue
)


class EndProcedureToolConfig(BaseModel):
    """EndProcedureToolConfig

    :param system_tool_type: system_tool_type, defaults to None
    :type system_tool_type: EndProcedureToolConfigSystemToolType, optional
    :param procedures: procedures, defaults to None
    :type procedures: Dict[str, EndProcedureToolConfigProceduresValue], optional
    :param completion_behavior: completion_behavior, defaults to None
    :type completion_behavior: EndProcedureCompletionBehavior, optional
    """

    system_tool_type: Optional[EndProcedureToolConfigSystemToolType] = Field(
        default=None
    )
    procedures: Optional[Dict[str, EndProcedureToolConfigProceduresValue]] = Field(
        default=None
    )
    completion_behavior: Optional[EndProcedureCompletionBehavior] = Field(default=None)
