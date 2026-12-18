from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SubtitlingPartialSubtitleMessageType = typing.Union[
    typing.Literal["partial_subtitle"], typing.Any
]


class SubtitlingPartialSubtitle(BaseModel):
    """The cue still being filled. Each one replaces the previous message with the same `cue_index` and only adds text at the end, though line breaks may move as the cue fills. A cue gets zero or more of these before its `committed_subtitle`, so it can arrive already committed.

    :param message_type: message_type
    :type message_type: SubtitlingPartialSubtitleMessageType
    :param cue_index: The cue's position in the session, counting from 0.
    :type cue_index: int
    :param lines: The cue's text, one entry per line.
    :type lines: List[str]
    :param start_ms: When to show the cue, in milliseconds since the session_started message. It doesn't change after the cue's first message.
    :type start_ms: int
    """

    message_type: SubtitlingPartialSubtitleMessageType = Field(
        default="partial_subtitle"
    )
    cue_index: int = Field(
        description="The cue's position in the session, counting from 0."
    )
    lines: List[str] = Field(description="The cue's text, one entry per line.")
    start_ms: int = Field(
        description="When to show the cue, in milliseconds since the session_started message. It doesn't change after the cue's first message."
    )
