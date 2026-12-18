from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

NumericUniformScoringMode = typing.Union[typing.Literal["numeric_uniform"], typing.Any]


class NumericUniformScoring(BaseModel):
    """NumericUniformScoring

    :param mode: mode, defaults to None
    :type mode: NumericUniformScoringMode, optional
    :param max_score: max_score
    :type max_score: int
    :param instructions: instructions, defaults to None
    :type instructions: str, optional
    """

    mode: Optional[NumericUniformScoringMode] = Field(default=None)
    max_score: int
    instructions: Optional[str] = Field(default=None)
