from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SubtitlingCommittedSubtitleMessageType = typing.Union[
    typing.Literal["committed_subtitle"], typing.Any
]


class SubtitlingCommittedSubtitle(BaseModel):
    """A finished cue, and the last message with its `cue_index`. Each cue is committed before any message for the next, so at most one cue is open at a time, and a session that ends normally commits every cue. The cue keeps the text its partials showed, except that its last word can move to the next cue: when the text after it starts with punctuation, such as ",", that has no room in this cue, the word moves with it so the next cue doesn't start with it.

    :param message_type: message_type
    :type message_type: SubtitlingCommittedSubtitleMessageType
    :param cue_index: The cue's position in the session, counting from 0.
    :type cue_index: int
    :param lines: The cue's text, one entry per line.
    :type lines: List[str]
    :param start_ms: When to show the cue, in milliseconds since the session_started message. It doesn't change after the cue's first message.
    :type start_ms: int
    :param end_ms: When to hide the cue, in milliseconds since the session_started message.
    :type end_ms: int
    """

    message_type: SubtitlingCommittedSubtitleMessageType = Field(
        default="committed_subtitle"
    )
    cue_index: int = Field(
        description="The cue's position in the session, counting from 0."
    )
    lines: List[str] = Field(description="The cue's text, one entry per line.")
    start_ms: int = Field(
        description="When to show the cue, in milliseconds since the session_started message. It doesn't change after the cue's first message."
    )
    end_ms: int = Field(
        description="When to hide the cue, in milliseconds since the session_started message."
    )
