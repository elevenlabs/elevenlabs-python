from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel

UpdateStateToolSuccessModelInputResultType = typing.Union[
    typing.Literal["update_state_success"], typing.Any
]

UpdateStateToolSuccessModelInputStatus = typing.Union[
    typing.Literal["success"], typing.Any
]


class UpdateStateToolSuccessModelInput(BaseModel):
    """UpdateStateToolSuccessModelInput

    :param result_type: result_type, defaults to None
    :type result_type: UpdateStateToolSuccessModelInputResultType, optional
    :param status: status, defaults to None
    :type status: UpdateStateToolSuccessModelInputStatus, optional
    :param updates: updates, defaults to None
    :type updates: Dict[str, Any], optional
    """

    result_type: Optional[UpdateStateToolSuccessModelInputResultType] = Field(
        default=None
    )
    status: Optional[UpdateStateToolSuccessModelInputStatus] = Field(default=None)
    updates: Optional[Dict[str, Any]] = Field(default=None)
