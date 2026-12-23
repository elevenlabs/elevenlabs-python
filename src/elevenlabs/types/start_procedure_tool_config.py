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
from .procedure_version_ref import ProcedureVersionRef
from .procedure_draft_ref import ProcedureDraftRef

StartProcedureToolConfigSystemToolType = typing.Union[
    typing.Literal["start_procedure"], typing.Any
]

# Union type for StartProcedureToolConfigProceduresValue
# Pydantic will attempt to validate against each type in order
StartProcedureToolConfigProceduresValue = Union[ProcedureVersionRef, ProcedureDraftRef]
# TypeAdapter for runtime validation of StartProcedureToolConfigProceduresValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

StartProcedureToolConfigProceduresValue_adapter: TypeAdapter[Any] = TypeAdapter(
    StartProcedureToolConfigProceduresValue
)


class StartProcedureToolConfig(BaseModel):
    """StartProcedureToolConfig

    :param system_tool_type: system_tool_type, defaults to None
    :type system_tool_type: StartProcedureToolConfigSystemToolType, optional
    :param procedures: procedures, defaults to None
    :type procedures: Dict[str, StartProcedureToolConfigProceduresValue], optional
    """

    system_tool_type: Optional[StartProcedureToolConfigSystemToolType] = Field(
        default=None
    )
    procedures: Optional[Dict[str, StartProcedureToolConfigProceduresValue]] = Field(
        default=None
    )
