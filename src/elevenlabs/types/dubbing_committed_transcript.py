from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

DubbingCommittedTranscriptMessageType = typing.Union[
    typing.Literal["committed_transcript"], typing.Any
]


class DubbingCommittedTranscript(BaseModel):
    """DubbingCommittedTranscript

    :param message_type: message_type
    :type message_type: DubbingCommittedTranscriptMessageType
    :param text: text
    :type text: str
    :param segment_id: segment_id
    :type segment_id: str
    :param start_s: start_s
    :type start_s: float
    :param end_s: end_s
    :type end_s: float
    :param speaker_id: speaker_id
    :type speaker_id: str
    """

    message_type: DubbingCommittedTranscriptMessageType = Field(
        default="committed_transcript"
    )
    text: str
    segment_id: str
    start_s: float
    end_s: float
    speaker_id: str
