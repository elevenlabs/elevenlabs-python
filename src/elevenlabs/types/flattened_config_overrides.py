from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class FlattenedConfigOverrides(BaseModel):
    """FlattenedConfigOverrides

    :param language: language, defaults to None
    :type language: str, optional
    :param first_message: first_message, defaults to None
    :type first_message: str, optional
    :param prompt: prompt, defaults to None
    :type prompt: str, optional
    :param voice_id: voice_id, defaults to None
    :type voice_id: str, optional
    """

    language: Optional[str] = Field(default=None)
    first_message: Optional[str] = Field(default=None)
    prompt: Optional[str] = Field(default=None)
    voice_id: Optional[str] = Field(default=None)
