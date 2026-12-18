from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class SoftTimeoutConfigOverride(BaseModel):
    """SoftTimeoutConfigOverride

    :param message: Message to show when the first soft timeout is reached while waiting for LLM response. Supports dynamic variables (e.g., {{system__time}}, {{custom_variable}})., defaults to None
    :type message: str, optional
    :param additional_soft_timeout_messages: Extra static filler messages for subsequent soft timeouts in the same LLM generation. The first timeout uses `message`. If fewer messages are configured than `max_soft_timeouts_per_generation`, the last configured message is repeated; otherwise a built-in filler is used., defaults to None
    :type additional_soft_timeout_messages: List[str], optional
    """

    message: Optional[str] = Field(
        default=None,
        description="Message to show when the first soft timeout is reached while waiting for LLM response. Supports dynamic variables (e.g., {{system__time}}, {{custom_variable}}).",
    )
    additional_soft_timeout_messages: Optional[List[str]] = Field(
        default=None,
        description="Extra static filler messages for subsequent soft timeouts in the same LLM generation. The first timeout uses `message`. If fewer messages are configured than `max_soft_timeouts_per_generation`, the last configured message is repeated; otherwise a built-in filler is used.",
    )
