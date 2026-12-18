from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

UpdateKeytermsMessageType = typing.Union[typing.Literal["update_keyterms"], typing.Any]


class UpdateKeyterms(BaseModel):
    """UpdateKeyterms

    :param message_type: message_type
    :type message_type: UpdateKeytermsMessageType
    :param keyterms: keyterms
    :type keyterms: List[str]
    """

    message_type: UpdateKeytermsMessageType = Field(default="update_keyterms")
    keyterms: List[str]
