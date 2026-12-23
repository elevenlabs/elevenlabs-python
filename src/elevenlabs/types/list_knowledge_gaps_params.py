from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ListKnowledgeGapsParamsSmbToolType = typing.Union[
    typing.Literal["list_knowledge_gaps"], typing.Any
]


class ListKnowledgeGapsParams(BaseModel):
    """ListKnowledgeGapsParams

    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: ListKnowledgeGapsParamsSmbToolType, optional
    """

    smb_tool_type: Optional[ListKnowledgeGapsParamsSmbToolType] = Field(default=None)
