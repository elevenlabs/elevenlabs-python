from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

KeytermsUpdatedMessageType = typing.Union[
    typing.Literal["keyterms_updated"], typing.Any
]


class KeytermsUpdated(BaseModel):
    """KeytermsUpdated

    :param message_type: message_type, defaults to None
    :type message_type: KeytermsUpdatedMessageType, optional
    :param channel_index: Zero-based audio channel index, present on multichannel sessions., defaults to None
    :type channel_index: int, optional
    :param keyterm_count: keyterm_count
    :type keyterm_count: int
    """

    message_type: Optional[KeytermsUpdatedMessageType] = Field(default=None)
    channel_index: Optional[int] = Field(
        default=None,
        description="Zero-based audio channel index, present on multichannel sessions.",
    )
    keyterm_count: int
