from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .reception_pronunciation_rule import ReceptionPronunciationRule


class ReceptionPronunciationRulesResponse(BaseModel):
    """The workspace's pronunciation rules, shared by every receptionist and the assistant.

    :param rules: The full list of pronunciation rules; sending it replaces the stored list., defaults to None
    :type rules: List[ReceptionPronunciationRule], optional
    """

    rules: Optional[List[ReceptionPronunciationRule]] = Field(
        default=None,
        description="The full list of pronunciation rules; sending it replaces the stored list.",
    )
