from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .end_procedure_tool_error_status import EndProcedureToolErrorStatus

EndProcedureToolResultErrorModelResultType = typing.Union[
    typing.Literal["end_procedure_error"], typing.Any
]


class EndProcedureToolResultErrorModel(BaseModel):
    """EndProcedureToolResultErrorModel

    :param result_type: result_type, defaults to None
    :type result_type: EndProcedureToolResultErrorModelResultType, optional
    :param status: status
    :type status: EndProcedureToolErrorStatus
    :param procedure_id: procedure_id, defaults to None
    :type procedure_id: str, optional
    :param message: message
    :type message: str
    """

    result_type: Optional[EndProcedureToolResultErrorModelResultType] = Field(
        default=None
    )
    status: EndProcedureToolErrorStatus
    procedure_id: Optional[str] = Field(default=None)
    message: str
