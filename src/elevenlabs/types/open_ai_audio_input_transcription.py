from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class OpenAiAudioInputTranscription(BaseModel):
    """OpenAiAudioInputTranscription

    :param language: Language code of the conversation (e.g. en, es, pt-br), used for transcription, speech and the model's reply language. Defaults to en., defaults to None
    :type language: str, optional
    """

    language: Optional[str] = Field(
        default=None,
        description="Language code of the conversation (e.g. en, es, pt-br), used for transcription, speech and the model's reply language. Defaults to en.",
    )
