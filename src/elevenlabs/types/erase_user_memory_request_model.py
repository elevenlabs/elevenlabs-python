from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class EraseUserMemoryRequestModel(BaseModel):
    """EraseUserMemoryRequestModel

    :param user_id: ID of the end user whose memory the agent is to erase. Find it from the `user_id` your conversation initiation data sent with Find Agents User By Identity.
    :type user_id: str
    :param opt_out: True turns the agent's memory off for this user in future conversations, false turns it back on. Left out, the user's current setting is kept., defaults to None
    :type opt_out: bool, optional
    """

    user_id: str = Field(
        description="ID of the end user whose memory the agent is to erase. Find it from the `user_id` your conversation initiation data sent with Find Agents User By Identity."
    )
    opt_out: Optional[bool] = Field(
        default=None,
        description="True turns the agent's memory off for this user in future conversations, false turns it back on. Left out, the user's current setting is kept.",
    )
