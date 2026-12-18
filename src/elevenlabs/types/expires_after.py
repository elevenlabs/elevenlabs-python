from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ExpiresAfterAnchor = typing.Union[typing.Literal["created_at"], typing.Any]


class ExpiresAfter(BaseModel):
    """ExpiresAfter

    :param anchor: anchor, defaults to None
    :type anchor: ExpiresAfterAnchor, optional
    :param seconds: seconds
    :type seconds: int
    """

    anchor: Optional[ExpiresAfterAnchor] = Field(default=None)
    seconds: int
