from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

FeedbackType = typing.Union[typing.Literal["feedback"], typing.Any]

FeedbackScore = typing.Union[typing.Literal["like", "dislike"], typing.Any]


class Feedback(BaseModel):
    """Feedback

    :param type: type, defaults to None
    :type type: FeedbackType, optional
    :param event_id: ID of the agent response event being rated.
    :type event_id: int
    :param score: Feedback score for the referenced agent response. Null clears any previously submitted feedback for the event., defaults to None
    :type score: FeedbackScore, optional
    """

    type: Optional[FeedbackType] = Field(default=None)
    event_id: int = Field(description="ID of the agent response event being rated.")
    score: Optional[FeedbackScore] = Field(
        default=None,
        description="Feedback score for the referenced agent response. Null clears any previously submitted feedback for the event.",
    )
