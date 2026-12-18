from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .reception_pronunciation_rule import ReceptionPronunciationRule


class ReceptionSetPronunciationRulesRequest(BaseModel):
    """Request model for replacing the workspace's pronunciation rules.

    :param rules: The full list of pronunciation rules; sending it replaces the stored list.
    :type rules: List[ReceptionPronunciationRule]
    """

    rules: List[ReceptionPronunciationRule] = Field(
        description="The full list of pronunciation rules; sending it replaces the stored list."
    )
