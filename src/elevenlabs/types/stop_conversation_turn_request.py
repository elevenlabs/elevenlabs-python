from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class StopConversationTurnRequest(BaseModel):
    """StopConversationTurnRequest

    :param turn_id: The turn to stop. If you omit it, the endpoint stops the latest turn of the conversation. Send it so that a late stop cannot stop a newer turn., defaults to None
    :type turn_id: str, optional
    """

    turn_id: Optional[str] = Field(
        default=None,
        description="The turn to stop. If you omit it, the endpoint stops the latest turn of the conversation. Send it so that a late stop cannot stop a newer turn.",
    )
