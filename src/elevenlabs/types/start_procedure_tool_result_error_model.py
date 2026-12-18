from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .start_procedure_tool_error_status import StartProcedureToolErrorStatus

StartProcedureToolResultErrorModelResultType = typing.Union[
    typing.Literal["start_procedure_error"], typing.Any
]


class StartProcedureToolResultErrorModel(BaseModel):
    """StartProcedureToolResultErrorModel

    :param result_type: result_type, defaults to None
    :type result_type: StartProcedureToolResultErrorModelResultType, optional
    :param status: status
    :type status: StartProcedureToolErrorStatus
    :param procedure_id: procedure_id, defaults to None
    :type procedure_id: str, optional
    :param message: message
    :type message: str
    """

    result_type: Optional[StartProcedureToolResultErrorModelResultType] = Field(
        default=None
    )
    status: StartProcedureToolErrorStatus
    procedure_id: Optional[str] = Field(default=None)
    message: str
