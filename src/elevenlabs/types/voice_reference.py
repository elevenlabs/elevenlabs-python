from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

VoiceReferenceType = typing.Union[typing.Literal["voice"], typing.Any]


class VoiceReference(BaseModel):
    """A voice this workspace can use.

    :param type: type
    :type type: VoiceReferenceType
    :param voice_id: The ID of a voice in this workspace.
    :type voice_id: str
    """

    type: VoiceReferenceType = Field(default="voice")
    voice_id: str = Field(description="The ID of a voice in this workspace.")
