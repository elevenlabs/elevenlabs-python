from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class PermittedLanguagePresetTranslation(BaseModel):
    """PermittedLanguagePresetTranslation

    :param source_hash: source_hash
    :type source_hash: str
    :param text: text
    :type text: str
    """

    source_hash: str
    text: str
