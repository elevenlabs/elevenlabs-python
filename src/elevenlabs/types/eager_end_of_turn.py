from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

EagerEndOfTurnMessageType = typing.Union[
    typing.Literal["eager_end_of_turn"], typing.Any
]


class EagerEndOfTurn(BaseModel):
    """EagerEndOfTurn

    :param message_type: message_type, defaults to None
    :type message_type: EagerEndOfTurnMessageType, optional
    :param channel_index: Zero-based audio channel index, present on multichannel sessions., defaults to None
    :type channel_index: int, optional
    :param text: text
    :type text: str
    :param turn_probability: turn_probability
    :type turn_probability: float
    """

    message_type: Optional[EagerEndOfTurnMessageType] = Field(default=None)
    channel_index: Optional[int] = Field(
        default=None,
        description="Zero-based audio channel index, present on multichannel sessions.",
    )
    text: str
    turn_probability: float
