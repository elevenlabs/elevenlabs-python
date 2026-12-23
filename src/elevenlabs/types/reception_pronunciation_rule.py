from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ReceptionPronunciationRule(BaseModel):
    """How the receptionist should say one word (or phrase) on calls. The rule rewrites only what the receptionist *says* — transcripts, messages and everything written keep the original spelling.

    :param word: word
    :type word: str
    :param pronunciation: pronunciation
    :type pronunciation: str
    """

    word: str
    pronunciation: str
