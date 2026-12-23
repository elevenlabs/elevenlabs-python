from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

UserActivityType = typing.Union[typing.Literal["user_activity"], typing.Any]


class UserActivity(BaseModel):
    """UserActivity

    :param type: type, defaults to None
    :type type: UserActivityType, optional
    """

    type: Optional[UserActivityType] = Field(default=None)
