from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

CommittedTranscriptEntitiesMessageType = typing.Union[
    typing.Literal["committed_transcript_entities"], typing.Any
]


class CommittedTranscriptEntitiesEntitiesItem(BaseModel):
    """CommittedTranscriptEntitiesEntitiesItem

    :param text: The text that was identified as an entity.
    :type text: str
    :param entity_type: The type of entity detected (e.g., 'credit_card', 'email_address', 'person_name').
    :type entity_type: str
    :param start_char: Start character position in the transcript text.
    :type start_char: int
    :param end_char: End character position in the transcript text.
    :type end_char: int
    """

    text: str = Field(description="The text that was identified as an entity.")
    entity_type: str = Field(
        description="The type of entity detected (e.g., 'credit_card', 'email_address', 'person_name')."
    )
    start_char: int = Field(
        description="Start character position in the transcript text."
    )
    end_char: int = Field(description="End character position in the transcript text.")


class CommittedTranscriptEntities(BaseModel):
    """CommittedTranscriptEntities

    :param message_type: message_type, defaults to None
    :type message_type: CommittedTranscriptEntitiesMessageType, optional
    :param channel_index: Zero-based audio channel index, present on multichannel sessions., defaults to None
    :type channel_index: int, optional
    :param text: text
    :type text: str
    :param entities: entities, defaults to None
    :type entities: List[CommittedTranscriptEntitiesEntitiesItem], optional
    """

    message_type: Optional[CommittedTranscriptEntitiesMessageType] = Field(default=None)
    channel_index: Optional[int] = Field(
        default=None,
        description="Zero-based audio channel index, present on multichannel sessions.",
    )
    text: str
    entities: Optional[List[CommittedTranscriptEntitiesEntitiesItem]] = Field(
        default=None
    )
