from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class EditedTranscript(BaseModel):
    """EditedTranscript

    :param message_type: message_type, defaults to None
    :type message_type: str, optional
    :param channel_index: Zero-based audio channel index, present on multichannel sessions., defaults to None
    :type channel_index: int, optional
    :param text: The committed transcript text the edit instruction was applied to.
    :type text: str
    :param edited_text: The edited transcript text. If no edits were made it will be identical to the `text` field.
    :type edited_text: str
    """

    message_type: Optional[str] = Field(default=None)
    channel_index: Optional[int] = Field(
        default=None,
        description="Zero-based audio channel index, present on multichannel sessions.",
    )
    text: str = Field(
        description="The committed transcript text the edit instruction was applied to."
    )
    edited_text: str = Field(
        description="The edited transcript text. If no edits were made it will be identical to the `text` field."
    )
