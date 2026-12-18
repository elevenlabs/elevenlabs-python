from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

StartProcedureToolResultSuccessModelResultType = typing.Union[
    typing.Literal["start_procedure_success"], typing.Any
]

StartProcedureToolResultSuccessModelStatus = typing.Union[
    typing.Literal["success"], typing.Any
]


class StartProcedureToolResultSuccessModel(BaseModel):
    """StartProcedureToolResultSuccessModel

    :param result_type: result_type, defaults to None
    :type result_type: StartProcedureToolResultSuccessModelResultType, optional
    :param status: status, defaults to None
    :type status: StartProcedureToolResultSuccessModelStatus, optional
    :param procedure_id: procedure_id
    :type procedure_id: str
    :param procedure_name: procedure_name
    :type procedure_name: str
    :param procedure_entry_workflow_node: procedure_entry_workflow_node, defaults to None
    :type procedure_entry_workflow_node: str, optional
    :param procedure_return_workflow_node: procedure_return_workflow_node, defaults to None
    :type procedure_return_workflow_node: str, optional
    :param message: message, defaults to None
    :type message: str, optional
    """

    result_type: Optional[StartProcedureToolResultSuccessModelResultType] = Field(
        default=None
    )
    status: Optional[StartProcedureToolResultSuccessModelStatus] = Field(default=None)
    procedure_id: str
    procedure_name: str
    procedure_entry_workflow_node: Optional[str] = Field(default=None)
    procedure_return_workflow_node: Optional[str] = Field(default=None)
    message: Optional[str] = Field(default=None)
