from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

BinaryScoringMode = typing.Union[typing.Literal["binary"], typing.Any]


class BinaryScoring(BaseModel):
    """BinaryScoring

    :param mode: mode, defaults to None
    :type mode: BinaryScoringMode, optional
    """

    mode: Optional[BinaryScoringMode] = Field(default=None)
