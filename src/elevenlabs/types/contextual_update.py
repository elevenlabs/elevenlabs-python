from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ContextualUpdateType = typing.Union[typing.Literal["contextual_update"], typing.Any]


class ContextualUpdate(BaseModel):
    """ContextualUpdate

    :param type: type, defaults to None
    :type type: ContextualUpdateType, optional
    :param text: Context text to inject into the conversation without interrupting.
    :type text: str
    :param context_id: Optional client-supplied identifier. When a newer update with the same context_id arrives, the older one supersedes it: the older update is dropped from the LLM view and visually marked as superseded in the rendered transcript., defaults to None
    :type context_id: str, optional
    """

    type: Optional[ContextualUpdateType] = Field(default=None)
    text: str = Field(
        description="Context text to inject into the conversation without interrupting."
    )
    context_id: Optional[str] = Field(
        default=None,
        description="Optional client-supplied identifier. When a newer update with the same context_id arrives, the older one supersedes it: the older update is dropped from the LLM view and visually marked as superseded in the rendered transcript.",
    )
