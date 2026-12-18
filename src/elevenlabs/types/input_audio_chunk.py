from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class InputAudioChunk(BaseModel):
    """InputAudioChunk

    :param message_type: message_type, defaults to None
    :type message_type: str, optional
    :param audio_base_64: audio_base_64
    :type audio_base_64: str
    :param commit: commit, defaults to None
    :type commit: bool, optional
    :param previous_text: previous_text, defaults to None
    :type previous_text: str, optional
    :param keyterm_library: A library of terms to recognize more accurately, supported by Scribe v3 Live models. Only set this on the first audio chunk, not as a query parameter. At most 10,000 terms are allowed, each at most 50 characters., defaults to None
    :type keyterm_library: List[str], optional
    """

    message_type: Optional[str] = Field(default=None)
    audio_base_64: str
    commit: Optional[bool] = Field(default=None)
    previous_text: Optional[str] = Field(default=None)
    keyterm_library: Optional[List[str]] = Field(
        default=None,
        description="A library of terms to recognize more accurately, supported by Scribe v3 Live models. Only set this on the first audio chunk, not as a query parameter. At most 10,000 terms are allowed, each at most 50 characters.",
    )
