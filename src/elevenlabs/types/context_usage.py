from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ContextUsageContextUsageEvent(BaseModel):
    """ContextUsageContextUsageEvent

    :param event_id: event_id
    :type event_id: int
    :param model: Identifier of the LLM whose context window is reported.
    :type model: str
    :param context_tokens: Prompt size of the turn's last LLM generation in provider tokens (uncached input plus cache reads and writes).
    :type context_tokens: int
    :param context_limit_tokens: The model's maximum context window size in tokens.
    :type context_limit_tokens: int
    """

    event_id: int
    model: str = Field(
        description="Identifier of the LLM whose context window is reported."
    )
    context_tokens: int = Field(
        description="Prompt size of the turn's last LLM generation in provider tokens (uncached input plus cache reads and writes)."
    )
    context_limit_tokens: int = Field(
        description="The model's maximum context window size in tokens."
    )


ContextUsageType = typing.Union[typing.Literal["context_usage"], typing.Any]


class ContextUsage(BaseModel):
    """ContextUsage

    :param context_usage_event: context_usage_event
    :type context_usage_event: ContextUsageContextUsageEvent
    :param type: type, defaults to None
    :type type: ContextUsageType, optional
    """

    context_usage_event: ContextUsageContextUsageEvent
    type: Optional[ContextUsageType] = Field(default=None)
