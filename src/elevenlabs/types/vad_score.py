from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class VadScoreVadScoreEvent(BaseModel):
    """VadScoreVadScoreEvent

    :param vad_score: vad_score
    :type vad_score: float
    """

    vad_score: float


VadScoreType = typing.Union[typing.Literal["vad_score"], typing.Any]


class VadScore(BaseModel):
    """VadScore

    :param vad_score_event: vad_score_event
    :type vad_score_event: VadScoreVadScoreEvent
    :param type: type, defaults to None
    :type type: VadScoreType, optional
    """

    vad_score_event: VadScoreVadScoreEvent
    type: Optional[VadScoreType] = Field(default=None)
