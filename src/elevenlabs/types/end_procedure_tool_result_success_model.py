from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .end_procedure_completion_behavior import EndProcedureCompletionBehavior

EndProcedureToolResultSuccessModelResultType = typing.Union[
    typing.Literal["end_procedure_success"], typing.Any
]

EndProcedureToolResultSuccessModelStatus = typing.Union[
    typing.Literal["success"], typing.Any
]


class EndProcedureToolResultSuccessModel(BaseModel):
    """EndProcedureToolResultSuccessModel

    :param result_type: result_type, defaults to None
    :type result_type: EndProcedureToolResultSuccessModelResultType, optional
    :param status: status, defaults to None
    :type status: EndProcedureToolResultSuccessModelStatus, optional
    :param procedure_id: procedure_id
    :type procedure_id: str
    :param procedure_name: procedure_name
    :type procedure_name: str
    :param completion_behavior: completion_behavior, defaults to None
    :type completion_behavior: EndProcedureCompletionBehavior, optional
    :param message: message, defaults to None
    :type message: str, optional
    """

    result_type: Optional[EndProcedureToolResultSuccessModelResultType] = Field(
        default=None
    )
    status: Optional[EndProcedureToolResultSuccessModelStatus] = Field(default=None)
    procedure_id: str
    procedure_name: str
    completion_behavior: Optional[EndProcedureCompletionBehavior] = Field(default=None)
    message: Optional[str] = Field(default=None)
