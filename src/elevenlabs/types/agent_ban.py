from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .ban_reason_type import BanReasonType


class AgentBan(BaseModel):
    """AgentBan

    :param at_unix: at_unix
    :type at_unix: int
    :param reason: reason, defaults to None
    :type reason: str, optional
    :param reason_type: reason_type
    :type reason_type: BanReasonType
    """

    at_unix: int
    reason: Optional[str] = Field(default=None)
    reason_type: BanReasonType
