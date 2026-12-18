from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .contextual_update_placement import ContextualUpdatePlacement

ContextualUpdateInputItemType = typing.Union[
    typing.Literal["contextual_update"], typing.Any
]


class ContextualUpdateInputItem(BaseModel):
    """ContextualUpdateInputItem

    :param type: type
    :type type: ContextualUpdateInputItemType
    :param text: Context for the agent that the user did not write, such as the client's current state.
    :type text: str
    :param context_id: What the update describes. The agent sees only the latest update for each `context_id`.
    :type context_id: str
    :param placement: Where the LLM view renders a contextual update., defaults to None
    :type placement: ContextualUpdatePlacement, optional
    """

    type: ContextualUpdateInputItemType = Field(default="contextual_update")
    text: str = Field(
        description="Context for the agent that the user did not write, such as the client's current state."
    )
    context_id: str = Field(
        description="What the update describes. The agent sees only the latest update for each `context_id`."
    )
    placement: Optional[ContextualUpdatePlacement] = Field(
        default=None, description="Where the LLM view renders a contextual update."
    )
