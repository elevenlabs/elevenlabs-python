from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

DummyToolResultModelResultType = typing.Union[typing.Literal["dummy"], typing.Any]


class DummyToolResultModel(BaseModel):
    """DummyToolResultModel

    :param result_type: result_type, defaults to None
    :type result_type: DummyToolResultModelResultType, optional
    """

    result_type: Optional[DummyToolResultModelResultType] = Field(default=None)
