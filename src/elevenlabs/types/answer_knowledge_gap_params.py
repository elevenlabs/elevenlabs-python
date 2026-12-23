from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

AnswerKnowledgeGapParamsSmbToolType = typing.Union[
    typing.Literal["answer_knowledge_gap"], typing.Any
]


class AnswerKnowledgeGapParams(BaseModel):
    """AnswerKnowledgeGapParams

    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: AnswerKnowledgeGapParamsSmbToolType, optional
    """

    smb_tool_type: Optional[AnswerKnowledgeGapParamsSmbToolType] = Field(default=None)
