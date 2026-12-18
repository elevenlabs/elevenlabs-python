from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

UpdateStateToolErrorModelInputResultType = typing.Union[
    typing.Literal["update_state_error"], typing.Any
]

UpdateStateToolErrorModelInputStatus = typing.Union[typing.Literal["error"], typing.Any]


class UpdateStateToolErrorModelInput(BaseModel):
    """UpdateStateToolErrorModelInput

    :param result_type: result_type, defaults to None
    :type result_type: UpdateStateToolErrorModelInputResultType, optional
    :param status: status, defaults to None
    :type status: UpdateStateToolErrorModelInputStatus, optional
    :param error: error
    :type error: str
    """

    result_type: Optional[UpdateStateToolErrorModelInputResultType] = Field(
        default=None
    )
    status: Optional[UpdateStateToolErrorModelInputStatus] = Field(default=None)
    error: str
