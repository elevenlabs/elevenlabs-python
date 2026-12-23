from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

CommittedTranscriptMessageType = typing.Union[
    typing.Literal["committed_transcript"], typing.Any
]


class CommittedTranscript(BaseModel):
    """CommittedTranscript

    :param message_type: message_type, defaults to None
    :type message_type: CommittedTranscriptMessageType, optional
    :param channel_index: Zero-based audio channel index, present on multichannel sessions., defaults to None
    :type channel_index: int, optional
    :param text: text
    :type text: str
    :param segment_index: Zero-based commit index, present when diarize is enabled or the session is resumable. Matches the segment_index in the corresponding diarized_transcript., defaults to None
    :type segment_index: int, optional
    """

    message_type: Optional[CommittedTranscriptMessageType] = Field(default=None)
    channel_index: Optional[int] = Field(
        default=None,
        description="Zero-based audio channel index, present on multichannel sessions.",
    )
    text: str
    segment_index: Optional[int] = Field(
        default=None,
        description="Zero-based commit index, present when diarize is enabled or the session is resumable. Matches the segment_index in the corresponding diarized_transcript.",
    )
