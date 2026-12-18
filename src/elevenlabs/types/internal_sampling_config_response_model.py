from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class InternalSamplingConfigResponseModel(BaseModel):
    """InternalSamplingConfigResponseModel

    :param focus: focus, defaults to None
    :type focus: float, optional
    :param similarity: similarity, defaults to None
    :type similarity: float, optional
    :param stability: stability, defaults to None
    :type stability: float, optional
    """

    focus: Optional[float] = Field(default=None)
    similarity: Optional[float] = Field(default=None)
    stability: Optional[float] = Field(default=None)
