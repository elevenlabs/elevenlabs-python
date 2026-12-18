from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

UpdateStateToolErrorModelOutputResultType = typing.Union[
    typing.Literal["update_state_error"], typing.Any
]

UpdateStateToolErrorModelOutputStatus = typing.Union[
    typing.Literal["error"], typing.Any
]


class UpdateStateToolErrorModelOutput(BaseModel):
    """UpdateStateToolErrorModelOutput

    :param result_type: result_type
    :type result_type: UpdateStateToolErrorModelOutputResultType
    :param status: status
    :type status: UpdateStateToolErrorModelOutputStatus
    :param error: error
    :type error: str
    """

    result_type: UpdateStateToolErrorModelOutputResultType = Field(
        default="update_state_error"
    )
    status: UpdateStateToolErrorModelOutputStatus = Field(default="error")
    error: str
