from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

MergedOutcomeStatus = typing.Union[typing.Literal["merged"], typing.Any]


class MergedOutcome(BaseModel):
    """MergedOutcome

    :param status: status, defaults to None
    :type status: MergedOutcomeStatus, optional
    :param version_id: version_id
    :type version_id: str
    :param at: at
    :type at: int
    :param by_user_id: by_user_id
    :type by_user_id: str
    """

    status: Optional[MergedOutcomeStatus] = Field(default=None)
    version_id: str
    at: int
    by_user_id: Optional[str]
