from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

OpenOutcomeStatus = typing.Union[typing.Literal["open"], typing.Any]


class OpenOutcome(BaseModel):
    """OpenOutcome

    :param status: status, defaults to None
    :type status: OpenOutcomeStatus, optional
    """

    status: Optional[OpenOutcomeStatus] = Field(default=None)
