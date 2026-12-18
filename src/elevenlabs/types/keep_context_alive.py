from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

KeepContextAliveText = typing.Union[typing.Literal[""], typing.Any]


class KeepContextAlive(BaseModel):
    """KeepContextAlive

    :param text: An empty string. Ignored by the server but resets the inactivity timeout for the context.
    :type text: KeepContextAliveText
    :param context_id: context_id
    :type context_id: str
    """

    text: KeepContextAliveText = Field(
        default="",
        description="An empty string. Ignored by the server but resets the inactivity timeout for the context.",
    )
    context_id: str
