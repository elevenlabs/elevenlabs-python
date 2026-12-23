from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

SpeakersMergedMessageType = typing.Union[typing.Literal["speakers_merged"], typing.Any]


class SpeakersMerged(BaseModel):
    """With diarize, two speaker_ids turned out to be one person: every earlier use of from_speaker_id, in partial or diarized transcripts, is to_speaker_id. Ids are never reused; merges chain, so apply them in the order received.

    :param message_type: message_type, defaults to None
    :type message_type: SpeakersMergedMessageType, optional
    :param channel_index: Zero-based audio channel index, present on multichannel sessions., defaults to None
    :type channel_index: int, optional
    :param from_speaker_id: from_speaker_id
    :type from_speaker_id: str
    :param to_speaker_id: to_speaker_id
    :type to_speaker_id: str
    """

    message_type: Optional[SpeakersMergedMessageType] = Field(default=None)
    channel_index: Optional[int] = Field(
        default=None,
        description="Zero-based audio channel index, present on multichannel sessions.",
    )
    from_speaker_id: str
    to_speaker_id: str
