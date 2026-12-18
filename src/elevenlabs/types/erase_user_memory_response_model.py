from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class EraseUserMemoryResponseModel(BaseModel):
    """EraseUserMemoryResponseModel

    :param erased_at_unix_secs: The agent remembers nothing about the user from before this time.
    :type erased_at_unix_secs: int
    :param opted_out: Whether the agent's memory is off for this user in future conversations.
    :type opted_out: bool
    """

    erased_at_unix_secs: int = Field(
        description="The agent remembers nothing about the user from before this time."
    )
    opted_out: bool = Field(
        description="Whether the agent's memory is off for this user in future conversations."
    )
