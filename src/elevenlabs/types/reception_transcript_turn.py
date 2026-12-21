from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .reception_transcript_role import ReceptionTranscriptRole


class ReceptionTranscriptTurn(BaseModel):
    """ReceptionTranscriptTurn

    :param role: role
    :type role: ReceptionTranscriptRole
    :param message: message
    :type message: str
    :param time_in_call_secs: time_in_call_secs
    :type time_in_call_secs: int
    """

    role: ReceptionTranscriptRole
    message: str
    time_in_call_secs: int
