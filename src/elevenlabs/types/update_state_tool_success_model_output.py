from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel

UpdateStateToolSuccessModelOutputResultType = typing.Union[
    typing.Literal["update_state_success"], typing.Any
]

UpdateStateToolSuccessModelOutputStatus = typing.Union[
    typing.Literal["success"], typing.Any
]


class UpdateStateToolSuccessModelOutput(BaseModel):
    """UpdateStateToolSuccessModelOutput

    :param result_type: result_type
    :type result_type: UpdateStateToolSuccessModelOutputResultType
    :param status: status
    :type status: UpdateStateToolSuccessModelOutputStatus
    :param updates: updates
    :type updates: Dict[str, Any]
    """

    result_type: UpdateStateToolSuccessModelOutputResultType = Field(
        default="update_state_success"
    )
    status: UpdateStateToolSuccessModelOutputStatus = Field(default="success")
    updates: Dict[str, Any]
