from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AddTurnCommentRequestModel(BaseModel):
    """AddTurnCommentRequestModel

    :param turn_index: Zero-based index of the transcript turn this comment refers to.
    :type turn_index: int
    :param comment: What went wrong at this turn.
    :type comment: str
    """

    turn_index: int = Field(
        description="Zero-based index of the transcript turn this comment refers to."
    )
    comment: str = Field(description="What went wrong at this turn.")
